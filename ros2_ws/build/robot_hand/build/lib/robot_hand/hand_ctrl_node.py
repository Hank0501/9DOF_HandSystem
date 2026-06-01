import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from robot_interfaces.action import GraspObject, ExecuteHandGesture
from robot_interfaces.msg import ThumbSensorInfo
from robot_interfaces.srv import ThumbSensorSetting
import threading
import time
import math
from rclpy.node import Node
from rclpy.executors import MultiThreadedExecutor
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from typing import Optional
from robot_hand.hand_driver import RobotHand, FingerID, JointID, FingerMode
from robot_hand.task import (
    TaskState,
    JointTrajectory,
    GestureTask,
    ReachingTask,
    GraspingTask,
    GESTURE_MOTION_TABLE,
    REACHING_MOTION_TABLE,
)


# ─────────────────────────────────────────────
#  HandCtrl node
# ─────────────────────────────────────────────
class HandControl(Node):

    TASK_UPDATE_HZ = 100.0  # task狀態檢查頻率
    FORCE_CTRL_HZ = 20.0  # 力量命令發送頻率
    FINGERTIP_FDK_HZ = 100.0  # 末端回傳頻率, 計算力量命令用
    FINGER_FDK_HZ = 5.0  # 手指狀態回頻率, 監控用
    JOINT_FDK_HZ = 2.0  # 關節狀態回傳頻率, 監控用
    GRAVITY_PARAM_HZ = 5.0  # 重力向量傳送頻率
    # CONTACT_CONFIRM_N = 3
    STALL_THRESHOLD = 0.8
    OFFLINE_TIMEOUT = 3.0

    def __init__(self):
        super().__init__("hand_control")
        self._cb_group = ReentrantCallbackGroup()

        # ── Task ─────────────────────────
        # GraspObject action 結束後繼續存活，所以放在 node 層級
        # Task 物件皆在 execute_cb 中建立，使用 current_XXX_task 持續指向該物件
        # ─────────────────────────────────────────────
        # 可延後初始化物件
        self._current_reaching_task: Optional[ReachingTask] = None
        self._current_grasping_task: Optional[GraspingTask] = None
        self._current_gesture_task: Optional[GestureTask] = None
        # Threading lock
        # 保護 self._current_XXX_task 指向哪個物件
        self._reaching_task_lock = threading.Lock()
        self._gesture_task_lock = threading.Lock()
        self._grasping_task_lock = threading.Lock()

        # ── gravity vector ────────────────────────
        # ─────────────────────────────────────────────
        self._grav_vec = [0.0, -9.81, 0.0]  # m/s^2, in palm frame
        self._grav_lock = threading.Lock()

        # ── RobotHand ────────────────────────
        # ─────────────────────────────────────────────
        self._hand = RobotHand(logger=self.get_logger())
        self._tf_hand_2_J6 = [
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
        ]  # transformation from hand frame to J6 frame

        self._hand.set_finger_state_resp_freq(
            {fid: True for fid in FingerID}, self.FINGER_FDK_HZ
        )
        self._hand.set_joint_state_resp_freq(
            {fid: True for fid in FingerID}, self.JOINT_FDK_HZ
        )

        # ── Sensor subsciber ──────────────────────
        # ─────────────────────────────────────────────
        # sensor節點在感測器開啟但無有效感測料時會送None過來,
        # 感測器關閉時不會送, 建議關閉感測器時主動把_sensor_data清理為None
        self._sensor_data = None
        self._contact_count = 0
        # 保護 self._sensor_data 指向誰
        self._sensor_lock = threading.Lock()
        self.create_subscription(
            ThumbSensorInfo,  # 替換成你的 sensor msg type
            "sensor_info",
            self._sensor_cb,
            10,
            callback_group=self._cb_group,
        )

        # ── Action Servers ────────────────────
        # ─────────────────────────────────────────────
        self._grasp_server = ActionServer(
            self,
            GraspObject,
            "grasp_object",
            goal_callback=self._grasp_goal_cb,
            cancel_callback=self._grasp_cancel_cb,
            execute_callback=self._grasp_execute_cb,
            callback_group=self._cb_group,
        )

        self._gesture_server = ActionServer(
            self,
            ExecuteHandGesture,
            "execute_hand_gesture",
            goal_callback=self._gesture_goal_cb,
            cancel_callback=self._gesture_cancel_cb,
            execute_callback=self._gesture_execute_cb,
            callback_group=self._cb_group,
        )

        # ── Service Client ────────────────────
        # ─────────────────────────────────────────────
        self._sensor_mode_client = self.create_client(
            ThumbSensorSetting,
            "thumb_sensor_setting",
            callback_group=self._cb_group,
        )

        # ── Timers ───────────────────────────
        # ─────────────────────────────────────────────
        # 力量命令 timer（常駐，靠 task 的 force_ctrl_active 控制是否真正發送）
        self._force_timer = self.create_timer(
            1.0 / self.FORCE_CTRL_HZ,
            self._force_timer_cb,
            callback_group=self._cb_group,
        )

        self._grav_timer = self.create_timer(
            1.0 / self.GRAVITY_PARAM_HZ,
            self._gravity_cb,
            callback_group=self._cb_group,
        )

        # ── CAN Read 執行緒 ───────────────────
        # ─────────────────────────────────────────────
        self._can_running = True
        self._can_thread = threading.Thread(target=self._can_read_loop, daemon=True)
        self._can_thread.start()

        self.get_logger().info("hand control node ready.")

    # ─────────────────────────────────────────
    #  Function to Safely  Acquire Shared-variables
    # ─────────────────────────────────────────
    def _get_sensor_data(self):
        with self._sensor_lock:
            return self._sensor_data

    def _set_sensor_data(self, msg):
        with self._sensor_lock:
            self._sensor_data = msg

    def _get_current_reaching_task(self):
        with self._reaching_task_lock:
            return self._current_reaching_task

    def _set_current_reaching_task(self, task):
        with self._reaching_task_lock:
            self._current_reaching_task = task

    def _get_current_gesture_task(self):
        with self._gesture_task_lock:
            return self._current_gesture_task

    def _set_current_gesture_task(self, task):
        with self._gesture_task_lock:
            self._current_gesture_task = task

    def _get_current_grasping_task(self):
        with self._grasping_task_lock:
            return self._current_grasping_task

    def _set_current_grasping_task(self, task):
        with self._grasping_task_lock:
            self._current_grasping_task = task

    # ─────────────────────────────────────────
    #  CAN Read Loop（獨立執行緒，blocking）
    # ─────────────────────────────────────────
    def _can_read_loop(self):
        # self.get_logger().info("CAN read thread started.")
        # while rclpy.ok() and self._can_running:
        #     result = self._hand.can_read_frame()
        #     if result is not None:
        #         can_id, data = result
        #         self._hand.set_hand_online(True)
        #         self._hand.update_from_can(can_id, data)
        self.get_logger().info("CAN read thread started.")
        last_recv_time = time.time()

        while rclpy.ok() and self._can_running:
            result = self._hand.can_read_frame()
            if result is not None:
                last_recv_time = time.time()
                if not self._hand.get_hand_online():
                    self._hand.set_hand_online(True)
                    self.get_logger().info("Robot hand back to online.")
                can_id, data = result
                self._hand.update_from_can(can_id, data)
            else:
                if time.time() - last_recv_time > self.OFFLINE_TIMEOUT:
                    if self._hand.get_hand_online():
                        self.get_logger().error(
                            f"Robot hand offline, shutting down node."
                        )
                    else:
                        self.get_logger().error(
                            f"Robot hand never came online, shutting down node."
                        )
                    self._hand.set_hand_online(False)
                    self.get_logger().error(
                        "Initiating node shutdown due to hand offline."
                    )
                    rclpy.shutdown()
                    return

    # ─────────────────────────────────────────
    #  Sensor Callback (OK)
    # ─────────────────────────────────────────
    def _sensor_cb(self, msg):
        self._set_sensor_data(msg)
        # self.get_logger().debug("Sensor callback received")
        # self.get_logger().debug(f"{msg}")

    # ─────────────────────────────────────────
    #  Gravity Timer  Callback
    # ─────────────────────────────────────────
    def _gravity_cb(self):
        """計算並直接對機器手寫入新的gravity"""
        with self._grav_lock:
            self._hand.set_grav_in_palm(self._grav_vec)

    # ─────────────────────────────────────────
    #  Force Timer（常駐）
    # ─────────────────────────────────────────
    def _force_timer_cb(self):
        grasping_task = self._get_current_grasping_task()
        if (
            grasping_task is None
            or grasping_task.get_state() != TaskState.FORCE_CTRLING
            or grasping_task.get_force_ctrl_active() is False
        ):
            return

        sensor = self._get_sensor_data()
        if sensor is None:
            # publish the result and stop force control
            # 告訴手臂夾取中途失敗了
            grasping_task.stop_grasping(TaskState.FAILED)
            self._set_sensor_mode(ThumbSensorSetting.Request.IDLE)
            return
        try:
            grasping_task.compute_and_send_force(sensor)
        except Exception as e:
            self.get_logger().warn(f"force_timer_cb 發生例外，停止力量控制: {e}")
            grasping_task.stop_grasping(TaskState.FAILED)
            self._set_sensor_mode(ThumbSensorSetting.Request.IDLE)

    # ─────────────────────────────────────────
    #  GraspObj Action
    # ─────────────────────────────────────────
    def _grasp_goal_cb(self, goal_request):
        """檢查參數是否合法（例如角度範圍、目標位置）
        判斷系統狀態是否允許（例如手正在動、busy）
        譬如只有在沒抓東西時才能接受GraspObj Action"""
        self.get_logger().info(f"GraspObj goal received: {goal_request.command_code}")

        if (
            goal_request.command_code != "grasping"
            and goal_request.command_code not in REACHING_MOTION_TABLE
        ):
            self.get_logger().warn(
                f"Unknown command_code of GraspObj action: {goal_request.command_code}"
            )
            return GoalResponse.REJECT

        cur_gesture = self._get_current_gesture_task()
        cur_reach = self._get_current_reaching_task()
        cur_grasp = self._get_current_grasping_task()

        if (
            goal_request.command_code != "grasping"
            and (cur_reach is None or cur_reach.is_terminal())
            and (cur_grasp is None or cur_grasp.is_terminal())
            and (cur_gesture is None or cur_gesture.is_terminal())
        ):
            return GoalResponse.ACCEPT  # or return GoalResponse.ACCEPT
        elif (
            goal_request.command_code == "grasping"
            and (cur_reach is not None and cur_reach.get_state() == TaskState.DONE)
            and (
                cur_grasp is not None
                and cur_grasp.get_state() == TaskState.FORCE_CTRLING
            )
            and (cur_gesture is None or cur_gesture.is_terminal())
        ):
            return GoalResponse.ACCEPT
        else:
            self.get_logger().info(
                f"GraspObj goal reject, current task state not permitted:"
            )
            if cur_grasp is not None:
                self.get_logger().info(f"cur_grasp state {cur_grasp.get_state()}")
            if cur_reach is not None:
                self.get_logger().info(f"cur_reaching state {cur_reach.get_state()}")
            if cur_gesture is not None:
                self.get_logger().info(f"cur_gesture state {cur_gesture.get_state()}")
            return GoalResponse.REJECT

    def _grasp_cancel_cb(self, goal_handle):
        self.get_logger().info("GraspObj cancel requested.")
        return CancelResponse.ACCEPT

    def _grasp_execute_cb(self, goal_handle):

        # 存取 goal
        goal = goal_handle.request
        self.get_logger().info(f"Executing GraspObj: {goal.command_code}")

        # ── command_code == "grasping" 直接跳到 grasping phase
        if goal.command_code == "grasping":
            task = self._get_current_grasping_task()
            if task.get_state() == TaskState.FORCE_CTRLING:
                return self._execute_grasping_phase(goal_handle, task)
            else:
                # if task is None or task.is_terminal():
                self.get_logger().error(
                    "Non-expected  non-grasping state , GraspObj 'grasping' rejected"
                )
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.GRASPING_INVALID
                goal_handle.abort()
                return result

        # ── Reaching Phase ────────────────────────
        # 直接建立一個新的 ReachingTask 物件，python GC 會處理掉沒再被指向的舊物件
        reaching_task = ReachingTask(
            logger=self.get_logger(),
            robot_hand=self._hand,
            command_code=goal.command_code,
        )

        # result 為 None 表示 reaching phase 成功, 繼續進行 grasping phase
        result = self._execute_reaching_phase(goal_handle, reaching_task)
        if result is not None:
            self.get_logger().info("Reaching task failed")
            return result

        # ── Grasping Phase ────────────────────────
        grasping_task = GraspingTask(
            logger=self.get_logger(),
            command_code=reaching_task.command_code,
            robot_hand=self._hand,
            fingers_list=reaching_task.fingers_list,
            hold_effort=goal.max_effort,
        )

        # reaching_task 是 local 的, 不會被改變指向, 沒有保護問題
        if reaching_task.get_state() == TaskState.DONE:
            self._hand.set_tf_PSens_resp_freq(
                {fid: True for fid in grasping_task.fingers_list}, self.FINGERTIP_FDK_HZ
            )
            time.sleep(0.01)
            result = self._execute_grasping_phase(goal_handle, grasping_task)
            if result.error_code != GraspObject.Result.SUCCESS:
                self._set_sensor_mode(ThumbSensorSetting.Request.IDLE)
            return result
        else:
            # 理論上不發生
            self.get_logger().error("Unexpected state after reaching phase")
            reaching_task.set_state(TaskState.FAILED)
            result = GraspObject.Result()
            result.error_code = GraspObject.Result.UNKNOWN
            if goal_handle.is_active:
                goal_handle.abort()
            return result

    # ─────────────────────────────────────────
    #  HandGesture Action
    # ─────────────────────────────────────────
    def _gesture_goal_cb(self, goal_request):
        """"""
        self.get_logger().info(
            f"HandGesture goal received: {goal_request.target_pose_name}"
        )

        if (
            goal_request.target_pose_name != "RELEASE"
            and goal_request.target_pose_name not in GESTURE_MOTION_TABLE
        ):
            self.get_logger().warn(
                f"Unknown target_pose_name of HandGesture action: {goal_request.target_pose_name}"
            )
            return GoalResponse.REJECT

        cur_gesture = self._get_current_gesture_task()
        cur_reach = self._get_current_reaching_task()
        cur_grasp = self._get_current_grasping_task()
        if (
            (goal_request.target_pose_name != "RELEASE")
            and (cur_reach is None or cur_reach.is_terminal())
            and (cur_grasp is None or cur_grasp.is_terminal())
            and (cur_gesture is None or cur_gesture.is_terminal())
        ):
            return GoalResponse.ACCEPT
        elif (
            (goal_request.target_pose_name == "RELEASE")
            and (cur_reach is None or cur_reach.is_terminal())
            and (
                cur_grasp is not None
                and cur_grasp.get_state() == TaskState.FORCE_CTRLING
            )
            and (cur_gesture is None or cur_gesture.is_terminal())
        ):
            """"""
            return GoalResponse.ACCEPT
        else:
            self.get_logger().info(
                f"HandGesture goal reject, current task state not permitted :"
            )
            if cur_grasp is not None:
                self.get_logger().info(f"cur_grasp state {cur_grasp.get_state()}")
            if cur_reach is not None:
                self.get_logger().info(f"cur_reaching state {cur_reach.get_state()}")
            if cur_gesture is not None:
                self.get_logger().info(f"cur_gesture state {cur_gesture.get_state()}")
            return GoalResponse.REJECT

    def _gesture_cancel_cb(self, goal_handle):
        """"""
        self.get_logger().info("HandGesture cancel requested.")
        return CancelResponse.ACCEPT

    def _gesture_execute_cb(self, goal_handle):
        """"""
        # 存取 goal
        goal = goal_handle.request
        self.get_logger().info(f"Executing HandGesture: {goal.target_pose_name}")

        # target_pose_name == "RELEASE", 先確認是否有grasping任務執行, 沒有的話, 回報reject
        # 有grasping任務正在執行的話, 根據現在角度生成target_pose並建立 task
        # 不是RELEASE的話, 直接根據target_pose_name建立task

        gesture_task = None
        if goal.target_pose_name == "RELEASE":
            grasping_task = self._get_current_grasping_task()
            if grasping_task is None or grasping_task.is_terminal():
                self.get_logger().info("No grasping, HandGesture 'RELEASE' rejected")
                result = ExecuteHandGesture.Result()
                result.error_code = ExecuteHandGesture.Result.COMMAND_REJECTED
                goal_handle.abort()
                return result
            else:
                """"""
                grasping_task.stop_grasping(
                    TaskState.DONE
                )  # 只有收到放開指令時, grasp task才會是以Done形式結束
                self._set_sensor_mode(ThumbSensorSetting.Request.IDLE)

                gesture_motion: dict[FingerID, dict[JointID, JointTrajectory]] = {}
                for fid in grasping_task.fingers_list:
                    finger = self._hand.get_finger_state(fid)
                    gesture_motion[fid] = {}
                    for joint_id, joint_state in finger.joint.items():
                        # self.get_logger().info(
                        #     f"finger {fid},joint {joint_id},angle {joint_state.angle}"
                        # )
                        gesture_motion[fid][joint_id] = JointTrajectory(
                            pos=[joint_state.angle * 0.9], vel=[0.0], time=[1.5]
                        )

                gesture_task = GestureTask(
                    logger=self.get_logger(),
                    robot_hand=self._hand,
                    target_pose_name=goal.target_pose_name,
                    motion=gesture_motion,
                )
        else:
            gesture_task = GestureTask(
                logger=self.get_logger(),
                robot_hand=self._hand,
                target_pose_name=goal.target_pose_name,
            )

        return self._execute_gesture_phase(goal_handle, gesture_task)

    # ─────────────────────────────────────────
    #  Other func.
    # ─────────────────────────────────────────

    def _execute_reaching_phase(
        self, goal_handle, reaching_task: ReachingTask, timeout=15.0
    ) -> Optional[GraspObject.Result]:
        """"""
        # ── Phase 1: 位置模式移動 ─────────────

        # 注意這時 self._current_grasp_task 仍指向舊的 ReachingTask 物件
        # 這邊打算重新將 self._current_grasp_task 指向新的 ReachingTask 物件
        # 為了避免 force_timer 正好在使用 self._current_grasp_task 時改動, 將其 lock 住
        self._set_current_reaching_task(reaching_task)

        # 檢查各手指模式
        reaching_task.check_and_set_pos_mode()
        # for finger_id in reaching_task.fingers_list:
        #     finger = self._hand.get_finger_state(finger_id)
        #     if finger.mode != FingerMode.POS:
        #         self._hand.set_finger_mode(finger_id, FingerMode.POS)
        #         time.sleep(0.01)
        #         self._hand.set_mode_trigger({finger_id: True})
        #         time.sleep(0.01)
        # self.get_logger().debug("Finger modes set to POS, starting trajectory")

        # 清除軌跡命令

        # 發送軌跡命令
        if not reaching_task.send_motion_traj():
            result = GraspObject.Result()
            result.error_code = GraspObject.Result.UNKNOWN
            goal_handle.abort()
            return result

        # sensor_data 清空並啟用感測器
        # service 啟用感測器
        self._set_sensor_data(None)
        self._set_sensor_mode(ThumbSensorSetting.Request.TRANSPARNET_ONLY)

        time.sleep(2.0)  # 此等待是為了讓有效sensor資料先抓到(測試時用)

        # 同步觸發軌跡命令
        reaching_task.start_motion()
        reaching_task.set_state(TaskState.POS_MOVING)
        time.sleep(
            0.5
        )  # 此等待式為了避免馬上進入下面的判斷, 因為這時回傳的軌跡進度可能是舊的

        period = 1.0 / self.TASK_UPDATE_HZ

        # 等待軌跡完成或取消
        t_start = time.time()
        while reaching_task.get_state() == TaskState.POS_MOVING:
            if not self._hand.get_hand_online():
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.UNKNOWN
                goal_handle.abort()
                return result

            # 檢查上層是否要求取消 action
            if goal_handle.is_cancel_requested:
                # reaching_task.request_cancel()
                reaching_task.stop_motion(TaskState.CANCELLED)  # 設定機器手停止軌跡
                goal_handle.canceled()
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.CANCELLED
                self.get_logger().info(
                    "Reaching phase canceled. Robotic hand traj tracking disabled."
                )
                return result

            sensor = self._get_sensor_data()
            self.get_logger().info(f"current sensor data :{sensor}")

            stall_levels = [
                self._hand.get_max_stall(fid) for fid in reaching_task.fingers_list
            ]
            is_stalled = any(s > self.STALL_THRESHOLD for s in stall_levels)
            traj_done = self._hand.is_all_traj_done(reaching_task.fingers_list)

            if sensor is not None and traj_done:
                self.get_logger().info("Reaching task successful")
                reaching_task.set_state(TaskState.DONE)
                return None  # 成功，繼續往 grasping phase
            elif is_stalled:
                self.get_logger().info("Reaching task stalled")
                reaching_task.stop_motion(TaskState.FAILED)  # 設定機器手停止軌跡
                # reaching_task.set_state(TaskState.FAILED)
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.STALLED
                goal_handle.abort()
                return result
            elif traj_done:
                self.get_logger().info("Reaching task end while grasp is empty")
                reaching_task.set_state(TaskState.FAILED)
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.EMPTY_GRASP
                goal_handle.abort()
                return result
            else:
                """正常移動中，持續等待"""
                # # 回報 feedback
                # feedback = GraspObject.Feedback()
                # feedback.stalled = False  # 可根據實際狀態調整
                # goal_handle.publish_feedback(feedback)
            time.sleep(period)

            # 逾時保護, 理論上不會發生
            if time.time() - t_start > timeout:
                self.get_logger().error("Unexpected reaching phase timeout.")
                reaching_task.set_state(TaskState.FAILED)
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.UNKNOWN
                goal_handle.abort()
                return result

    def _execute_grasping_phase(
        self, goal_handle, grasping_task: GraspingTask, timeout=3.0
    ) -> GraspObject.Result:
        """"""
        # ── Phase 2: 力量控制 + 夾取判斷 ──────

        self._set_current_grasping_task(grasping_task)

        # 啟用timer計算
        sensor = self._get_sensor_data()
        if sensor is None:
            self.get_logger().info(
                "Sensor data unavailable, action 'grasp_object' abort."
            )
            grasping_task.stop_grasping(TaskState.FAILED)
            result = GraspObject.Result()
            result.error_code = GraspObject.Result.EMPTY_GRASP
            goal_handle.abort()
            return result
        self.get_logger().debug("Sensor data available, starting force timer")
        grasping_task.set_force_ctrl_active(True)
        grasping_task.set_state(TaskState.FORCE_CTRLING)

        time.sleep(2.0 * 1 / self.FORCE_CTRL_HZ)

        # 檢查各手指模式並切換為force
        grasping_task.check_and_set_force_mode()
        # for finger_id in grasping_task.fingers_list:
        #     finger = self._hand.get_finger_state(finger_id)
        #     if finger.mode != FingerMode.FORCE:
        #         self._hand.set_finger_mode(finger_id, FingerMode.FORCE)
        #         time.sleep(0.01)
        # self._hand.set_mode_trigger({fid: True for fid in grasping_task.fingers_list})
        # time.sleep(0.01)

        # 檢查5秒內感測器資料是否穩定, 抓取是否持續
        period = 1.0 / self.TASK_UPDATE_HZ
        t_start = time.time()
        while time.time() - t_start < timeout:
            if not self._hand.get_hand_online():
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.UNKNOWN
                goal_handle.abort()
                return result

            # 檢查上層是否要求取消 action
            if goal_handle.is_cancel_requested:
                grasping_task.stop_grasping(TaskState.CANCELLED)  # 先取消抓取
                # grasping_task.request_cancel()
                goal_handle.canceled()
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.CANCELLED
                self.get_logger().info(
                    "Grasping phase canceled. Robotic hand switch to pos mode."
                )
                return result

            # 檢查這次抓取成不成功
            # 譬如, 3秒內 sensor要一直顯示成功
            sensor = self._get_sensor_data()
            if sensor is None:
                self.get_logger().info(
                    "Sensor data lost during grasping phase, aborting grasp."
                )
                grasping_task.stop_grasping(TaskState.FAILED)  # 停止抓取
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.GRASPING_INVALID
                goal_handle.abort()
                return result

            time.sleep(period)

        # ── 返回結果（force_ctrl_active 繼續為 True）
        self.get_logger().info("Grasping task successful")
        grasping_task.set_state(TaskState.FORCE_CTRLING)
        result = GraspObject.Result()
        result.error_code = GraspObject.Result.SUCCESS
        if goal_handle.is_active:
            goal_handle.succeed()
        else:
            self.get_logger().warn("Goal is not active")
        return result

    def _execute_gesture_phase(
        self, goal_handle, gesture_task: GestureTask, timeout=15.0
    ) -> Optional[GraspObject.Result]:
        """"""
        self._set_current_gesture_task(gesture_task)
        gesture_task.check_and_set_pos_mode()

        # 清除軌跡命令

        # 發送軌跡命令
        if not gesture_task.send_motion_traj():
            result = ExecuteHandGesture.Result()
            result.error_code = ExecuteHandGesture.Result.UNKNOWN
            goal_handle.abort()
            return result

        # 觸發軌跡
        gesture_task.start_motion()
        gesture_task.set_state(TaskState.POS_MOVING)

        # 等待軌跡完成
        rate_hz = self.TASK_UPDATE_HZ
        period = 1.0 / rate_hz

        t_start = time.time()
        while gesture_task.get_state() == TaskState.POS_MOVING:

            if not self._hand.get_hand_online():
                result = ExecuteHandGesture.Result()
                result.error_code = ExecuteHandGesture.Result.UNKNOWN
                goal_handle.abort()
                return result

            # 檢查上層是否要求取消 action
            if goal_handle.is_cancel_requested:
                # gesture_task.request_cancel()
                gesture_task.stop_motion(TaskState.CANCELLED)  # 設定機器手停止軌跡
                goal_handle.canceled()
                result = ExecuteHandGesture.Result()
                result.error_code = ExecuteHandGesture.Result.CANCELLED
                self.get_logger().info(
                    "Gesture canceled. Robotic hand traj tracking disabled."
                )
                return result

            stall_levels = [
                self._hand.get_max_stall(fid) for fid in gesture_task.fingers_list
            ]
            is_stalled = any(s > self.STALL_THRESHOLD for s in stall_levels)
            traj_done = self._hand.is_all_traj_done(gesture_task.fingers_list)

            if traj_done:
                self.get_logger().info("Gesture task successful")
                gesture_task.set_state(TaskState.DONE)
                result = ExecuteHandGesture.Result()
                result.error_code = ExecuteHandGesture.Result.SUCCESS
                if goal_handle.is_active:
                    goal_handle.succeed()
                else:
                    self.get_logger().warn("Goal is not active")
                return result
            elif is_stalled:
                self.get_logger().info("Gesture task stalled")
                gesture_task.stop_motion()  # 設定機器手停止軌跡
                gesture_task.set_state(TaskState.FAILED)
                result = ExecuteHandGesture.Result()
                result.error_code = ExecuteHandGesture.Result.STALLED
                goal_handle.abort()
                return result
            else:
                """正常移動中，持續等待"""

            time.sleep(period)
            # 逾時保護, 理論上不會發生
            if time.time() - t_start > timeout:
                self.get_logger().error("Unexpected reaching phase timeout.")
                gesture_task.set_state(TaskState.FAILED)
                result = ExecuteHandGesture.Result()
                result.error_code = ExecuteHandGesture.Result.UNKNOWN
                goal_handle.abort()
                return result

    def _set_sensor_mode(self, mode: int) -> bool:
        if not self._sensor_mode_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().warn("ThumbSensorSetting service not available.")
            return False

        req = ThumbSensorSetting.Request()
        req.sensor_mode = mode
        future = self._sensor_mode_client.call_async(req)

        timeout = 2.0
        t_start = time.time()
        while not future.done():
            if time.time() - t_start > timeout:
                self.get_logger().warn("ThumbSensorSetting service call timeout.")
                return False
            time.sleep(0.01)

        if future.result() is not None and future.result().success:
            self.get_logger().debug(f"Sensor mode set to {mode}")
            return True
        else:
            self.get_logger().warn("ThumbSensorSetting service call failed.")
            return False

    # ─────────────────────────────────────────
    #  shutdown func.
    # ─────────────────────────────────────────
    def shutdown(self):
        print("Shutting down HandControl node...")
        # 對機器手發出 idle 指示
        for finger_id in FingerID:
            self._hand.set_finger_mode(finger_id, FingerMode.IDLE)
            self._hand.set_mode_trigger({finger_id: True})

        # 停止 Force Timer
        grasping_task = self._get_current_grasping_task()
        if grasping_task is not None:
            #     grasping_task.set_force_ctrl_active(False)
            grasping_task.stop_grasping(TaskState.FAILED)

        # 關閉 CAN read 執行緒（daemon=True 所以主程式結束會自動死，但明確 join 比較乾淨）
        self._can_running = False
        self._hand.shutdown()  # 關閉機器手
        self._can_thread.join(timeout=2.0)
        if self._can_thread.is_alive():
            print("CAN read thread did not stop in time.")


# ─────────────────────────────────────────────
#  HandCtrl node entry point
# ─────────────────────────────────────────────
def main(args=None):
    rclpy.init(args=args)

    hand_control = HandControl()

    # 使用 MultiThreadedExecutor 運行節點
    executor = MultiThreadedExecutor()
    executor.add_node(hand_control)

    # 等待機器手上線，最多等 OFFLINE_TIMEOUT 秒
    hand_control.get_logger().info("Waiting for robot hand to come online...")
    t_start = time.time()
    while not hand_control._hand.get_hand_online():
        if time.time() - t_start > HandControl.OFFLINE_TIMEOUT:
            hand_control.get_logger().error(
                "Robot hand did not come online, shutting down."
            )
            hand_control.shutdown()
            hand_control.destroy_node()
            rclpy.shutdown()
            return
        time.sleep(0.1)
    hand_control.get_logger().info("Robot hand online, starting node.")

    try:
        executor.spin()
    finally:
        hand_control.shutdown()
        executor.shutdown()
        hand_control.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
