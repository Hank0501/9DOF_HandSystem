import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from robot_interfaces.action import GraspObject, ExecuteHandGesture
from robot_interfaces.msg import ThumbSensorInfo, Gravity
import threading
import time
from rclpy.node import Node
from rclpy.executors import MultiThreadedExecutor
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from typing import Optional
from robot_hand.hand_driver import RobotHand, FingerID, FingerMode
from robot_hand.task import TaskState, ReachingTask, GraspingTask


# ─────────────────────────────────────────────
#  HandCtrl node
# ─────────────────────────────────────────────
class HandControl(Node):

    TASK_UPDATE_HZ = 100.0  # task狀態檢查頻率
    FORCE_CTRL_HZ = 1.0  # 力量命令發送頻率
    HAND_FDK_Hz = 100.0
    CONTACT_CONFIRM_N = 3
    STALL_THRESHOLD = 0.8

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
        # Threading lock
        # 保護 self._current_XXX_task 指向誰
        self._reaching_task_lock = threading.Lock()
        self._grasping_task_lock = threading.Lock()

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

        # ── gravity vector ────────────────────────
        # ─────────────────────────────────────────────
        self._grav_vec = [0.0, 0.0, -9.81]  # m/s^2, in J6 frame
        self._grav_lock = threading.Lock()
        self._hand.set_grav_in_palm(self._grav_vec)

        # ── Sensor subsciber ──────────────────────
        # ─────────────────────────────────────────────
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
        # self._gesture_server = ActionServer(
        #     self,
        #     ExeHandGesture,
        #     "execute_hand_gesture",
        #     goal_callback=self._gesture_goal_cb,
        #     cancel_callback=self._gesture_cancel_cb,
        #     execute_callback=self._gesture_execute_cb,
        #     callback_group=self._cb_group,
        # )

        # ── Timers ───────────────────────────
        # ─────────────────────────────────────────────
        # 力量命令 timer（常駐，靠 task 的 force_ctrl_active 控制是否真正發送）
        self._force_timer = self.create_timer(
            1.0 / self.FORCE_CTRL_HZ,
            self._force_timer_cb,
            callback_group=self._cb_group,
        )

        # ── CAN Read 執行緒 ───────────────────
        # ─────────────────────────────────────────────
        self._can_running = True
        self._can_thread = threading.Thread(target=self._can_read_loop, daemon=True)
        self._can_thread.start()

        self.get_logger().info("HandCtrlNode ready.")

    # ─────────────────────────────────────────
    #  Safely Function to Acquire Shared-variables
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
        self.get_logger().info("CAN read thread started.")
        while rclpy.ok() and self._can_running:
            result = self._hand.can_read_frame()
            if result is not None:
                can_id, data = result
                self._hand.update_from_can(can_id, data)

    # ─────────────────────────────────────────
    #  Gravity Callback
    # ─────────────────────────────────────────
    # def _gravity_cb(self, msg):
    #     """計算並直接對機器手寫入新的gravity"""

    # ─────────────────────────────────────────
    #  Sensor Callback (OK)
    # ─────────────────────────────────────────
    def _sensor_cb(self, msg):
        self.get_logger().debug("Sensor callback received")
        # Schmitt trigger
        with self._sensor_lock:
            if any(msg.wrench_basis):
                self._contact_count = min(
                    self._contact_count + 1, self.CONTACT_CONFIRM_N
                )
                if self._contact_count >= self.CONTACT_CONFIRM_N:
                    self._sensor_data = msg
                    self.get_logger().debug(f"{msg}")
                    self.get_logger().debug("Sensor data confirmed")
            else:
                self._contact_count = max(self._contact_count - 1, -1)
                if self._contact_count < 0:
                    self._sensor_data = None

    # ─────────────────────────────────────────
    #  Force Timer（常駐）
    # ─────────────────────────────────────────
    def _force_timer_cb(self):
        task = self._get_current_grasping_task()
        if task is None or task.get_force_ctrl_active() is False:
            return

        sensor = self._get_sensor_data()
        if sensor is None:
            # publish the result and stop force control
            task.set_force_ctrl_active(False)
            return
        try:
            task.compute_and_send_force(sensor)
        except Exception as e:
            self.get_logger().error(f"force_timer_cb 發生例外，停止力量控制: {e}")
            task.set_force_ctrl_active(False)

    # ─────────────────────────────────────────
    #  GraspObj Action
    # ─────────────────────────────────────────
    def _grasp_goal_cb(self, goal_request):
        """檢查參數是否合法（例如角度範圍、目標位置）
        判斷系統狀態是否允許（例如手正在動、busy）
        譬如只有在沒抓東西時才能接受GraspObj Action"""
        self.get_logger().info(f"GraspObj goal received: {goal_request.command_code}")

        cur_reach = self._get_current_reaching_task()
        cur_grasp = self._get_current_grasping_task()
        if (cur_reach is None or cur_reach.is_terminal()) and (
            cur_grasp is None or cur_grasp.is_terminal()
        ):
            return GoalResponse.ACCEPT  # or return GoalResponse.ACCEPT
        else:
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
            if task is None or task.is_terminal():
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.GRASPING_INVALID
                goal_handle.abort()
                return result
            return self._execute_grasping_phase(goal_handle, task)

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
            finger_list=reaching_task.fingers_list,
            hold_effort=goal.max_effort,
        )

        # reaching_task 是 local 的, 不會被改變指向, 沒有保護問題
        if reaching_task.get_state() == TaskState.DONE:
            self._hand.set_tf_PSens_resp_freq(
                {fid: True for fid in grasping_task.finger_list}, self.HAND_FDK_Hz
            )
            time.sleep(1.0)
            return self._execute_grasping_phase(goal_handle, grasping_task)
        else:
            self.get_logger().error("Unexpected state after reaching phase")
            result = GraspObject.Result()
            result.error_code = GraspObject.Result.UNKNOWN
            if goal_handle.is_active:
                goal_handle.abort()
            return result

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
        for finger_id in reaching_task.fingers_list:
            finger = self._hand.get_finger_state(finger_id)
            if finger.mode != FingerMode.POS:
                self._hand.set_finger_mode(finger_id, FingerMode.POS)
                time.sleep(0.01)
                self._hand.set_mode_trigger({finger_id: True})
                time.sleep(0.01)
        self.get_logger().debug("Finger modes set to POS, starting trajectory")

        # 發送軌跡命令
        if reaching_task.start_pos_phase():
            self.get_logger().debug("All trajectory command sent")
        else:
            self.get_logger().error("Failed to start reaching phase")
            result = GraspObject.Result()
            result.error_code = GraspObject.Result.UNKNOWN
            goal_handle.abort()
            return result

        # sensor_data 清空並啟用感測器
        self._set_sensor_data(None)
        # publish 啟用感測器

        # 同步觸發軌跡命令
        self._hand.set_pos_cmd_enable(
            {finger_id: True for finger_id in reaching_task.fingers_list}
        )
        reaching_task.set_state(TaskState.POS_MOVING)
        self.get_logger().debug("Trajectory command enabled")

        rate_hz = self.TASK_UPDATE_HZ
        period = 1.0 / rate_hz

        # 等待軌跡完成或取消
        t_start = time.time()
        while reaching_task.get_state() == TaskState.POS_MOVING:
            # 檢查上層是否要求取消 action
            if goal_handle.is_cancel_requested:
                reaching_task.request_cancel()
                goal_handle.canceled()
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.CANCELLED
                return result
            sensor = self._get_sensor_data()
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
                # 設定機器手停止軌跡
                reaching_task.set_state(TaskState.FAILED)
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
                self.get_logger().error("Reaching phase timeout.")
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
        # sensor = self._get_sensor_data()
        # if sensor is  None:
        #     grasping_task.state = TaskState.FAILED
        #     result = GraspObject.Result()
        #     result.error_code = GraspObject.Result.EMPTY_GRASP
        #     goal_handle.abort()
        #     return result
        self.get_logger().debug("Sensor data available, starting force timer")
        grasping_task.set_force_ctrl_active(True)

        # 檢查各手指模式並切換為force
        for finger_id in grasping_task.finger_list:
            finger = self._hand.get_finger_state(finger_id)
            if finger.mode != FingerMode.FORCE:
                self._hand.set_finger_mode(finger_id, FingerMode.FORCE)
                time.sleep(0.01)
        self._hand.set_mode_trigger({fid: True for fid in grasping_task.finger_list})
        time.sleep(0.01)
        grasping_task.set_state(TaskState.FORCE_CTRLING)
        self.get_logger().debug("Finger modes set to FORCE, starting force control")

        # 檢查5秒內感測器資料是否穩定, 抓取是否持續
        period = 1.0 / self.TASK_UPDATE_HZ
        t_start = time.time()
        while time.time() - t_start < timeout:
            # 檢查上層是否要求取消 action
            if goal_handle.is_cancel_requested:
                grasping_task.request_cancel()
                goal_handle.canceled()
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.CANCELLED
                return result

            # 檢查這次抓取成不成功
            # 譬如, 5秒內 失敗次數少於10次
            sensor = self._get_sensor_data()
            if sensor is None:
                self.get_logger().info(
                    "Sensor data lost during grasping phase, aborting grasp."
                )
                grasping_task.set_force_ctrl_active(False)
                grasping_task.set_state(TaskState.FAILED)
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
            self.get_logger().warn("Goal 已不在 active 狀態，跳過 succeed()")
        return result

    # ─────────────────────────────────────────
    #  ExeHandGesture Action
    # ─────────────────────────────────────────
    # def _gesture_goal_cb(self, goal_request):
    #     self.get_logger().info(f"ExeHandGesture goal: {goal_request.target_pose_name}")
    #     return GoalResponse.ACCEPT

    # def _gesture_cancel_cb(self, goal_handle):
    #     return CancelResponse.ACCEPT

    # async def _gesture_execute_cb(self, goal_handle):
    #     goal = goal_handle.request
    #     task = GestureTask(self.hand, goal.target_pose_name)

    #     if not task.start():
    #         result = ExeHandGesture.Result()
    #         result.error_code = ExeHandGesture.Result.COMMAND_REJECTED
    #         goal_handle.succeed()
    #         return result

    #     period = 1.0 / self.TASK_UPDATE_HZ

    #     while task.state == TaskState.POS_MOVING:
    #         if goal_handle.is_cancel_requested:
    #             task.request_cancel()
    #             goal_handle.canceled()
    #             result = ExeHandGesture.Result()
    #             result.error_code = ExeHandGesture.Result.CANCELLED
    #             return result

    #         if task.check_done():
    #             task.state = TaskState.DONE
    #             break

    #         time.sleep(period)

    #     result = ExeHandGesture.Result()
    #     result.error_code = task.error_code
    #     goal_handle.succeed()
    #     self.get_logger().info(f"ExeHandGesture done: {goal.target_pose_name}")
    #     return result

    def shutdown(self):
        print("Shutting down HandControl node...")
        # 對機器手發出 idle 指示
        for finger_id in FingerID:
            self._hand.set_finger_mode(finger_id, FingerMode.IDLE)
            self._hand.set_mode_trigger({finger_id: True})

        # 停止 Force Timer
        task = self._get_current_grasping_task()
        if task is not None:
            task.set_force_ctrl_active(False)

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
