import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from robot_hand_interfaces.action import GraspObject, ExecuteHandGesture
from robot_hand_interfaces.msg import SensorInfo, CheckHand
from robot_hand_interfaces.srv import SensorSetting
import threading
import time
import math
import numpy as np
from rclpy.node import Node
from rclpy.executors import MultiThreadedExecutor
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from typing import Optional
from robot_hand.hand_driver import RobotHand, FingerID, JointID, FingerMode, CANID
from robot_hand.task import (
    TaskState,
    GestureTask,
    ReachingTask,
    GraspingTask,
)
from robot_hand.control.trajectory import JointTrajectory
from robot_hand.control.motion_profiles import GESTURE_MOTION_TABLE, REACHING_MOTION_TABLE
from robot_hand.constant import SENSOR_FRAME_MAP, CONTACT_FRAME_MAP
import tf2_ros
from tf2_ros import TransformBroadcaster, StaticTransformBroadcaster
from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener
from geometry_msgs.msg import TransformStamped
from dm_robotics.transformations import transformations as tr  # 四元數工具

SENSOR_MODE_MAP = {
    "IDLE": SensorSetting.Request.IDLE,
    "CONNECTOR_A": SensorSetting.Request.CONNECTOR_A,
    "FAN": SensorSetting.Request.FAN,
}


# ─────────────────────────────────────────────
#  HandCtrl node
# ─────────────────────────────────────────────
class HandControl(Node):

    TASK_UPDATE_HZ = 10.0  # task狀態檢查頻率
    FORCE_CTRL_HZ = 10.0  # 力量命令計算與發送頻率
    FINGERTIP_FDK_HZ = 10.0  # 末端回傳頻率, 計算力量命令用
    FINGER_FDK_HZ = 2.0  # 手指狀態回傳頻率, 監控用
    JOINT_FDK_HZ = 5.0  # 關節狀態回傳頻率, 監控用
    GRAVITY_PARAM_HZ = 5.0  # 重力向量傳送頻率
    STALL_THRESHOLD = 0.8
    OFFLINE_TIMEOUT = 3.0  # 機器手斷線最大時間, 超過此時間皆無收到CAN封包視為斷線
    FINGER_FRAME_PUB_HZ = 5.0  # 發布手指末端座標與手掌座標轉換至tf2的頻率
    HAND_STATE_PUB_HZ = 2.0  # 發布機器手是否在線與task狀態的頻率

    # 固定座標轉換
    # palm to fanuc_flange

    # Nomial transformation
    # POSEULAR_FANUC_FLANGE_PALM = np.array(
    #     [-0.0245, 0.09775, 0.066, math.radians(-2.092), 0.0, 0.0]
    # )  # x, y, z, yaw, pitch, roll

    # Nomial transformation
    # POSEULAR_ADAPTER_PALM = np.array(
    #     [-0.0245, 0.09775, 0.066, 0.0, 0.0, 0.0] # CAD
    # )

    POSEULAR_FANUC_FLANGE_PALM = np.array(
        [
            -0.0205879,
            0.0980529,
            0.0680019,
            math.radians(-2.03775),
            math.radians(0.077232),
            math.radians(0.300246),
        ]  # from calibration
    )

    POSEULAR_ADAPTER_ADAPTEREND = np.array(
        [
            -0.05,
            0.0,
            0.09 + 0.01,
            0.0,
            0.0,
            0.0,
        ]  # measured, old one : [-0.05, 0.0, 0.1077, 0.0, 0.0, 0.0]
    )

    POSEULAR_FANUC_FLANGE_ADAPTER = np.array(
        [0.0, 0.0, 0.0, math.radians(-2.092), 0.0, 0.0]  # measured
    )

    # Palm end for palm-fanuc_flange calibration
    # --------------------------------------------------#
    POSEULAR_PALM_PALMEND1 = np.array(
        [-0.015, 0.04325, 0.120, 0.0, 0.0, 0.0]  # measured
    )

    POSEULAR_PALM_PALMEND2 = np.array(
        [0.040, 0.04325, 0.100, 0.0, 0.0, 0.0]  # measured
    )

    POSEULAR_PALM_PALMEND3 = np.array([0.015, 0.0, 0.080, 0.0, 0.0, 0.0])  # measured

    POSEULAR_PALM_PALMEND4 = np.array(
        [-0.015, -0.02375, 0.040, 0.0, 0.0, 0.0]  # measured
    )

    POSEULAR_PALM_PALMEND5 = np.array(
        [-0.045, 0.00975, 0.060, 0.0, 0.0, 0.0]  # measured
    )

    # thumb end for validation
    # --------------------------------------------------#
    POSEULAR_THUMBLINK3_THUMB_VALEND1 = np.array(
        [0.011, 0.016, 0, 0.0, 0.0, 0.0]  # measured
    )

    # thumb end for thumb DH calibration
    # --------------------------------------------------#
    POSEULAR_THUMBLINK2_THUMB_CALEND1 = np.array(
        [0.08125, 0.015, -0.005, 0.0, 0.0, 0.0]  # measured
    )

    POSEULAR_THUMBLINK2_THUMB_CALEND2 = np.array(
        [0.05575, 0.050, -0.020, 0.0, 0.0, 0.0]  # measured
    )

    POSEULAR_THUMBLINK2_THUMB_CALEND3 = np.array(
        [0.0, 0.082225, 0.020, 0.0, 0.0, 0.0]  # measured
    )

    POSEULAR_THUMBLINK2_THUMB_CALEND4 = np.array(
        [0.07105, -0.040, 0.01, 0.0, 0.0, 0.0]  # measured
    )

    # Real thumb static tf
    # --------------------------------------------------#
    POSEULAR_PALM_THUMBBASE = np.array(
        [0.03475, -0.0175, -0.02325, 0.0, 0.0, 1.5707963]  # measured
    )
    POSEULAR_THUMBLINK3_THUMBSENSOR = np.array(
        [-0.058, 0.012, 0.0, -1.5707963, -1.5707963, 0.0]  # measured
    )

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
        self._grav_vec = [0.0, -9.81, 0.0]  # m/s^2, in palm frame, default value
        self._grav_lock = threading.Lock()

        # ── 手臂連線狀態（palm -> wbase tf 是否可查得）──
        self._is_arm_online: Optional[bool] = None  # None = 尚未確認過連線狀態
        self._arm_lock = threading.Lock()

        # ── RobotHand ────────────────────────
        # ─────────────────────────────────────────────
        self._hand = RobotHand(logger=self.get_logger())

        # 保護 reinit 過程不被 watchdog 重入
        self._reinit_lock = threading.Lock()

        # ── CAN Read 執行緒 ───────────────────
        # ─────────────────────────────────────────────
        self._can_running = True
        # daemon為true, python 要退出時不會等這條執行緒做完
        self._can_thread = threading.Thread(target=self._can_read_loop, daemon=True)
        self._can_thread.start()

        # 開機當下嘗試一次同步 ping：
        #   手已開（手開了才開RPi）→ ping 成功 → 直接初始化
        #   手還沒開（RPi先開）    → ping 失敗 → 交給 watchdog timer 持續等待
        if self._hand.ping(timeout=0.5):
            self.robot_hand_init()
            self._hand.set_hand_online(True)
            self.get_logger().info("Robot hand detected, initialized at startup.")
        else:
            self._hand.set_hand_online(False)
            self.get_logger().warn(
                "Robot hand not detected at startup, waiting for link..."
            )

        # ── Sensor Subsciber ──────────────────────
        # ─────────────────────────────────────────────
        # sensor節點在感測器開啟但無有效感測料時會送None過來,
        # 感測器關閉時不會送, 建議關閉感測器時主動把_sensor_data清理為None
        self._sensor_data = None
        # 保護 self._sensor_data 指向誰, ex: 舊的還是新的SensorInfo.msg()
        self._sensor_lock = threading.Lock()
        self.create_subscription(
            SensorInfo,
            "sensor_info",
            self._sensor_cb,
            10,
            callback_group=self._cb_group,
        )

        # ── CheckHand Publisher ──────────────────────
        self._check_hand_publisher = self.create_publisher(
            CheckHand,
            "check_hand",
            10,
            callback_group=self._cb_group,
        )

        # ── Action Servers ────────────────────
        # ─────────────────────────────────────────────
        self._is_action_running = False
        self._action_lock = threading.Lock()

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
            SensorSetting,
            "sensor_setting",
            callback_group=self._cb_group,
        )

        # ── Service Server ────────────────────
        # ─────────────────────────────────────────────
        # self._check_hand_server = self.create_service(
        #     Trigger,
        #     "check_hand",
        #     self._check_hand_cb,
        #     callback_group=self._cb_group,
        # )

        # self._check_task_server = self.create_service(
        #     CheckTask,
        #     "check_task",
        #     self._check_task_cb,
        #     callback_group=self._cb_group,
        # )

        # ── tf2 ───────────────────────────
        # ─────────────────────────────────────────────
        # TF2 Broadcaster（發布手指 frame）
        self._tf_broadcaster = TransformBroadcaster(self)

        # TF2 Static Broadcaster（發布固定安裝變換，如感測器到手掌）
        self._static_broadcaster = StaticTransformBroadcaster(self)

        static_list = [
            ("fanuc_flange", "palm", self.POSEULAR_FANUC_FLANGE_PALM),
            ("fanuc_flange", "adapter", self.POSEULAR_FANUC_FLANGE_ADAPTER),
            ("adapter", "adapter_end", self.POSEULAR_ADAPTER_ADAPTEREND),
            ("palm", "palm_end1", self.POSEULAR_PALM_PALMEND1),
            ("palm", "palm_end2", self.POSEULAR_PALM_PALMEND2),
            ("palm", "palm_end3", self.POSEULAR_PALM_PALMEND3),
            ("palm", "palm_end4", self.POSEULAR_PALM_PALMEND4),
            ("palm", "palm_end5", self.POSEULAR_PALM_PALMEND5),
            (
                "real_thumb_link2",
                "thumb_cal_end1",
                self.POSEULAR_THUMBLINK2_THUMB_CALEND1,
            ),
            (
                "real_thumb_link2",
                "thumb_cal_end2",
                self.POSEULAR_THUMBLINK2_THUMB_CALEND2,
            ),
            (
                "real_thumb_link2",
                "thumb_cal_end3",
                self.POSEULAR_THUMBLINK2_THUMB_CALEND3,
            ),
            (
                "real_thumb_link2",
                "thumb_cal_end4",
                self.POSEULAR_THUMBLINK2_THUMB_CALEND4,
            ),
            (
                "real_thumb_link3",
                "thumb_val_end1",
                self.POSEULAR_THUMBLINK3_THUMB_VALEND1,
            ),
            ("palm", "real_thumb_base", self.POSEULAR_PALM_THUMBBASE),
            (
                "real_thumb_link3",
                "real_thumb_sensor",
                self.POSEULAR_THUMBLINK3_THUMBSENSOR,
            ),
        ]
        self._static_broadcaster.sendTransform(
            [self._make_tf(h, c, p) for h, c, p in static_list]
        )

        # TF2 Buffer + Listener（查詢座標）
        self._tf_buffer = Buffer()
        self._tf_listener = TransformListener(self._tf_buffer, self)

        # ── Timers ───────────────────────────
        # ─────────────────────────────────────────────
        # 力量命令 timer（常駐，靠 task 的 force_ctrl_active 控制是否真正發送）
        self._force_timer = self.create_timer(
            1.0 / self.FORCE_CTRL_HZ,
            self._force_timer_cb,
            callback_group=self._cb_group,
        )

        # 固定頻率發送重力向量給機器手
        self._grav_timer = self.create_timer(
            1.0 / self.GRAVITY_PARAM_HZ,
            self._gravity_cb,
            callback_group=self._cb_group,
        )

        # 建立 timer 定期用tf2更新手指 frame (tf_PSens)
        self._finger_frame_timer = self.create_timer(
            1.0 / self.FINGER_FRAME_PUB_HZ,
            self._publish_finger_frames_cb,
            callback_group=self._cb_group,
        )

        # 建立 timer 定期用topic發布是否在線與task狀態
        self._hand_state_timer = self.create_timer(
            1.0 / self.HAND_STATE_PUB_HZ,
            self._publish_hand_state_cb,
            callback_group=self._cb_group,
        )

        # 定期檢查機器手連線狀態；離線時主動 ping，偵測到上線就重新初始化
        self._link_watchdog_timer = self.create_timer(
            1.5,  # 1Hz 就夠，太快容易和CAN bus其他流量搶頻寬
            self._link_watchdog_cb,
            callback_group=self._cb_group,
        )

        # self.get_logger().info("hand control node ready.")

    # ─────────────────────────────────────────
    #  Function to Safely Acquire Shared-variables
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

    def _get_action_running(self):
        with self._action_lock:
            return self._is_action_running

    def _set_action_running(self, val):
        with self._action_lock:
            self._is_action_running = val
        # time.sleep(1.0)

    def _get_arm_online(self):
        with self._arm_lock:
            return self._is_arm_online

    def _set_arm_online(self, val):
        with self._arm_lock:
            self._is_arm_online = val

    # ─────────────────────────────────────────
    #  CAN Read Loop（獨立執行緒，blocking）
    # ─────────────────────────────────────────
    def _can_read_loop(self):
        """重複迴圈, 持續讀取機器手回傳的CAN資料"""
        """若指定時間未接收到資料則視為機器手斷線, 主動關閉力控與sensor"""
        """通常機器手斷線代表需要人為介入, 但如果自動連線回來的話也能正常運作"""

        self.get_logger().info("CAN read thread started.")
        last_recv_time = time.time()

        while rclpy.ok() and self._can_running:
            result = self._hand.can_read_frame()
            if result is not None:
                last_recv_time = time.time()
                can_id, data = result
                self._hand.update_from_can(can_id, data)
            else:
                if (
                    self._hand.get_hand_online()
                    and time.time() - last_recv_time > self.OFFLINE_TIMEOUT
                ):
                    self.get_logger().error("Robot hand offline (CAN timeout).")
                    grasping_task = self._get_current_grasping_task()
                    if grasping_task is not None:
                        grasping_task.stop_grasping(TaskState.FAILED)
                    self._set_sensor_mode("IDLE")
                    self._hand.set_hand_online(False)
                    # 注意：不 return，讓 loop 繼續跑，
                    # 等 watchdog ping 成功後會呼叫 robot_hand_init() 重新初始化

    # ─────────────────────────────────────────
    #  Sensor Callback (OK)
    # ─────────────────────────────────────────
    def _sensor_cb(self, msg):
        self._set_sensor_data(msg)
        # self.get_logger().debug("Sensor callback received")
        # self.get_logger().debug(f"{msg}")

    # ─────────────────────────────────────────
    #  Finger Frame Pub Timer Callback
    # ─────────────────────────────────────────
    def _publish_finger_frames_cb(self):
        """"""
        if not self._hand.get_hand_online():
            return

        for fid in FingerID:
            finger = self._hand.get_finger_state(fid)

            if finger.resp_switch[CANID.CANID_TF_PSENS_TRAN_RESP]:
                # 只推送有開啟CANID_TF_PSENS_RESP功能的手指的 tf_PSens
                t = TransformStamped()
                t.header.stamp = self.get_clock().now().to_msg()
                t.header.frame_id = "palm"
                t.child_frame_id = SENSOR_FRAME_MAP.get(fid)
                t.transform.translation.x = finger.tf_PSens[0]  # x in m
                t.transform.translation.y = finger.tf_PSens[1]  # y in m
                t.transform.translation.z = finger.tf_PSens[2]  # z in m
                t.transform.rotation.w = finger.tf_PSens[3]  # qw
                t.transform.rotation.x = finger.tf_PSens[4]  # qx
                t.transform.rotation.y = finger.tf_PSens[5]  # qy
                t.transform.rotation.z = finger.tf_PSens[6]  # qz
                self._tf_broadcaster.sendTransform(t)
                # if(fid == FingerID.THUMB):
                # self.get_logger().debug(f"Translation of T_PSens from STM32: {finger.tf_PSens[0]}, {finger.tf_PSens[1]}, {finger.tf_PSens[2]}")
                # self.get_logger().debug(f"===============================")

            # for Thumb Calibration
            if fid == FingerID.THUMB:

                def dh_transform(theta, d, a, alpha):
                    ct, st = np.cos(theta), np.sin(theta)
                    ca, sa = np.cos(alpha), np.sin(alpha)

                    return np.array(
                        [
                            [ct, -st * ca, st * sa, a * ct],
                            [st, ct * ca, -ct * sa, a * st],
                            [0.0, sa, ca, d],
                            [0.0, 0.0, 0.0, 1.0],
                        ]
                    )

                # The angle received from the STM32 already includes the offset.
                theta1 = finger.joint[JointID.JOINT1].angle
                theta2 = finger.joint[JointID.JOINT2].angle
                theta3 = finger.joint[JointID.JOINT3].angle
                d1 = 0.0 + 0.001050705
                d2 = 0.0 - 0.000931316
                d3 = 0.0
                a1 = 52.0 / 1000.0 - 0.000043
                a2 = 80.0 / 1000.0 + 0.000831597
                a3 = 80.0 / 1000.0
                alpha1 = -1.0472 + 0.000848649
                alpha2 = 0.0 - 0.00736498
                alpha3 = 0.0

                T01 = dh_transform(theta1, d1, a1, alpha1)
                T12 = dh_transform(theta2, d2, a2, alpha2)
                T23 = dh_transform(theta3, d3, a3, alpha3)

                poseular_01 = tr.hmat_to_poseuler(T01, "ZYX")
                poseular_12 = tr.hmat_to_poseuler(T12, "ZYX")
                poseular_23 = tr.hmat_to_poseuler(T23, "ZYX")
                self._publish_transforms(
                    "real_thumb_base", "real_thumb_link1", poseular_01
                )
                self._publish_transforms(
                    "real_thumb_link1", "real_thumb_link2", poseular_12
                )
                self._publish_transforms(
                    "real_thumb_link2", "real_thumb_link3", poseular_23
                )

    # ─────────────────────────────────────────
    #  Hand State Pub Timer Callback
    # ─────────────────────────────────────────
    def _publish_hand_state_cb(self):
        msg = CheckHand()

        if self._hand.get_hand_online():
            msg.is_online = True
        else:
            msg.is_online = False

        reaching_task = self._get_current_reaching_task()
        grasping_task = self._get_current_grasping_task()
        gesture_task = self._get_current_gesture_task()

        STATE_MAP = {
            TaskState.IDLE: CheckHand.RUNNING,
            TaskState.POS_MOVING: CheckHand.RUNNING,
            TaskState.FORCE_CTRLING: CheckHand.RUNNING,
            TaskState.DONE: CheckHand.DONE,
            TaskState.FAILED: CheckHand.FAILED,
            TaskState.CANCELLED: CheckHand.CANCELLED,
        }

        # task 非 None 才去找狀態
        msg.reaching = (
            STATE_MAP.get(reaching_task.get_state(), CheckHand.NONE)
            if reaching_task
            else CheckHand.NONE
        )
        msg.grasping = (
            STATE_MAP.get(grasping_task.get_state(), CheckHand.NONE)
            if grasping_task
            else CheckHand.NONE
        )
        msg.gesture = (
            STATE_MAP.get(gesture_task.get_state(), CheckHand.NONE)
            if gesture_task
            else CheckHand.NONE
        )

        self._check_hand_publisher.publish(msg)

    # ─────────────────────────────────────────
    #  Gravity Timer  Callback
    # ─────────────────────────────────────────
    def _gravity_cb(self):
        """計算並直接對機器手寫入新的gravity"""
        # self.get_logger().debug("gravity_cb called")
        if not self._hand.get_hand_online():
            return

        # 自訂容忍時間：略大於手臂那端joint state/tf的發布週期，避免正常抖動誤判
        ARM_TF_STALE_THRESHOLD = 1.0  # 秒，依你手臂tf實際發布頻率調整

        try:
            transform = self._tf_buffer.lookup_transform(
                "palm", "sys_ref", rclpy.time.Time()
            )
        except Exception as e:
            # None(從未確認過) 或 True(原本在線) → 都要記一次「現在是離線」
            if self._get_arm_online() is not False:
                self.get_logger().warn(
                    f"Arm tf (palm->sys_ref) unavailable, keep last known gravity. Error msg : {e}"
                )
                self._set_arm_online(False)
            return

        # ── 新增：檢查資料新鮮度 ──
        now = self.get_clock().now()
        data_time = rclpy.time.Time.from_msg(transform.header.stamp)
        age = (now - data_time).nanoseconds / 1e9

        if age > ARM_TF_STALE_THRESHOLD:
            if self._get_arm_online() is not False:
                self.get_logger().warn(
                    f"Arm tf (palm->wbase) stale (age={age:.2f}s), keep last known gravity."
                )
                self._set_arm_online(False)
            return

        if self._is_arm_online is not True:
            self.get_logger().info(
                "Arm tf (palm->wbase) available, gravity tracking resumed."
            )
            self._set_arm_online(True)

        # ── 旋轉（四元數）──
        qx = transform.transform.rotation.x
        qy = transform.transform.rotation.y
        qz = transform.transform.rotation.z
        qw = transform.transform.rotation.w
        # ── 四元數轉歐拉角 ──
        v_rot = tr.quat_rotate(np.array([qw, qx, qy, qz]), np.array([0.0, 0.0, -9.81]))
        with self._grav_lock:
            self._grav_vec = [v_rot[0], v_rot[1], v_rot[2]]
            self._hand.set_grav_in_palm(self._grav_vec)

    # ─────────────────────────────────────────
    #  Force Timer（常駐）
    # ─────────────────────────────────────────
    def _force_timer_cb(self):

        if not self._hand.get_hand_online():
            return

        grasping_task = self._get_current_grasping_task()
        if (
            grasping_task is None
            or grasping_task.get_state() != TaskState.FORCE_CTRLING
            or grasping_task.get_force_ctrl_active() is False
        ):
            return

        # ── 關節角度安全網檢查 ──
        # 放在 sensor 檢查與 compute_and_send_force 之前,
        # 一旦偵測到跑飛就不再送出這輪可能讓情況惡化的力量命令
        if not grasping_task.check_joint_deviation():
            self.get_logger().error(
                "Joint deviation exceeded safety limit, stopping force control."
            )
            grasping_task.stop_grasping(TaskState.FAILED)
            self._set_sensor_mode("IDLE")
            return

        sensor = self._get_sensor_data()
        if sensor is None or not sensor.is_object_deteced:
            grasping_task.stop_grasping(TaskState.FAILED)
            self._set_sensor_mode("IDLE")
            return
        try:
            grasping_task.compute_and_send_force(sensor)
        except Exception as e:
            self.get_logger().warn(f"force_timer_cb 發生例外，停止力量控制: {e}")
            grasping_task.stop_grasping(TaskState.FAILED)
            self._set_sensor_mode("IDLE")

    # ─────────────────────────────────────────
    #  CheckHand CheckTask Service Callback
    # ─────────────────────────────────────────
    # def _check_hand_cb(self, request, response):
    #     """回應當前指定 task 的狀態與機器手連線情況"""

    #     task_type = request.task_state
    #     if self._hand.get_hand_online():
    #         response.success = True
    #     else:
    #         response.success = False
    #     return response

    # def _check_task_cb(self, request, response):
    #     """回應當前指定 task 的狀態"""

    #     task_type = request.task_state
    #     # response.hand_isOnLine = self._hand.get_hand_online()

    #     if task_type == CheckTask.Request.REACHING:
    #         task = self._get_current_reaching_task()
    #     elif task_type == CheckTask.Request.GRASPING:
    #         task = self._get_current_grasping_task()
    #     elif task_type == CheckTask.Request.GESTURE:
    #         task = self._get_current_gesture_task()
    #     else:
    #         self.get_logger().warn(f"CheckTask: unknown task_state {task_type}")
    #         response.state_result = CheckTask.Response.UNKNOWN
    #         return response

    #     if task is None:
    #         # 從未建立過，視為尚未執行
    #         self.get_logger().debug(
    #             f"CheckTask: task type {task_type} has never been created"
    #         )
    #         response.state_result = CheckTask.Response.NONE
    #         return response

    #     state = task.get_state()

    #     STATE_MAP = {
    #         TaskState.IDLE: CheckTask.Response.RUNNING,
    #         TaskState.POS_MOVING: CheckTask.Response.RUNNING,
    #         TaskState.FORCE_CTRLING: CheckTask.Response.RUNNING,
    #         TaskState.DONE: CheckTask.Response.DONE,
    #         TaskState.FAILED: CheckTask.Response.FAILED,
    #         TaskState.CANCELLED: CheckTask.Response.CANCELLED,
    #     }

    #     response.state_result = STATE_MAP.get(state, CheckTask.Response.NONE)
    #     self.get_logger().debug(
    #         f"CheckTask: task_type={task_type}, state={state} -> {response.state_result}"
    #     )
    #     return response

    # ─────────────────────────────────────────
    #  GraspObj Action
    # ─────────────────────────────────────────
    def _grasp_goal_cb(self, goal_request):
        """檢查參數是否合法（例如角度範圍、目標位置）
        判斷系統狀態是否允許(例如手正在動、busy)
        譬如只有在沒抓東西時才能接受GraspObj Action"""
        self.get_logger().info(
            f"GraspObj action goal received: {goal_request.command_code},  max_effort : {goal_request.max_effort}"
        )

        if self._get_action_running():
            self.get_logger().warn(
                f"An action execute callback is running, GraspObj action rejected."
            )
            return GoalResponse.REJECT

        if not self._hand.get_hand_online():
            self.get_logger().warn(f"Robot_hand is offline, GraspObj action rejected.")
            return GoalResponse.REJECT

        if (
            goal_request.command_code != "GRASPING"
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
            goal_request.command_code != "GRASPING"
            and (cur_reach is None or cur_reach.is_terminal())
            and (cur_grasp is None or cur_grasp.is_terminal())
            and (cur_gesture is None or cur_gesture.is_terminal())
        ):
            self._set_action_running(True)
            return GoalResponse.ACCEPT  # or return GoalResponse.ACCEPT
        elif (
            goal_request.command_code == "GRASPING"
            and (cur_reach is not None and cur_reach.get_state() == TaskState.DONE)
            and (
                cur_grasp is not None
                and cur_grasp.get_state() == TaskState.FORCE_CTRLING
            )
            and (cur_gesture is None or cur_gesture.is_terminal())
        ):
            self._set_action_running(True)
            return GoalResponse.ACCEPT
        else:
            self.get_logger().info(
                f"GraspObj action goal rejected, current task state not permitted:"
            )
            if cur_grasp is not None:
                self.get_logger().info(f"cur_grasp state {cur_grasp.get_state()}")
            if cur_reach is not None:
                self.get_logger().info(f"cur_reaching state {cur_reach.get_state()}")
            if cur_gesture is not None:
                self.get_logger().info(f"cur_gesture state {cur_gesture.get_state()}")
            return GoalResponse.REJECT

    def _grasp_cancel_cb(self, goal_handle):
        self.get_logger().info("GraspObj action cancel requested.")
        return CancelResponse.ACCEPT

    def _grasp_execute_cb(self, goal_handle):

        try:
            # 存取 goal
            goal = goal_handle.request
            self.get_logger().info(f"Executing GraspObj action : {goal.command_code}")

            # ── command_code == "grasping" 直接跳到 grasping phase
            # ──────────────────────────────────────────
            if goal.command_code == "GRASPING":
                task = self._get_current_grasping_task()
                task.hold_effort = goal.max_effort
                self._set_current_grasping_task(task)

                if task is None or task.get_state() != TaskState.FORCE_CTRLING:
                    self.get_logger().error(
                        "Non-expected non-grasping state , GraspObj action goal 'GRASPING' rejected"
                    )
                    result = GraspObject.Result()
                    result.error_code = GraspObject.Result.UNKNOWN
                    goal_handle.abort()
                    return result
                elif task.get_state() == TaskState.FORCE_CTRLING:
                    result = self._execute_grasping_phase(goal_handle, task)
                    if result.error_code != GraspObject.Result.SUCCESS:
                        self._set_sensor_mode("IDLE")
                    return result

            # ── Reaching Phase ────────────────────────
            # ──────────────────────────────────────────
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
                self._set_sensor_mode("IDLE")
                return result

            # ── Grasping Phase ────────────────────────
            # ──────────────────────────────────────────
            # 根據 command_code 決定抓取的基本資訊
            contacts = []
            for fid in reaching_task.fingers_list:
                contacts.append(dict(type="surface", mu=0.5, gamma=0.1))

            grasping_task = GraspingTask(
                logger=self.get_logger(),
                tf_buffer=self._tf_buffer,
                command_code=reaching_task.command_code,
                robot_hand=self._hand,
                fingers_list=reaching_task.fingers_list,
                hold_effort=goal.max_effort,
                contacts=contacts,
            )

            # 啟用機器手回傳末端座標
            self._hand.set_tf_PSens_resp_freq(
                {fid: True for fid in grasping_task.fingers_list}, self.FINGERTIP_FDK_HZ
            )
            time.sleep(0.01)

            # 主動驗證 tf 是否已進 buffer
            TF_TIMEOUT_SEC = 15.0
            TF_RETRY_INTERVAL = 0.1
            t_start = time.time()
            while time.time() - t_start < TF_TIMEOUT_SEC:
                all_ready = True
                for finger_id in reaching_task.fingers_list:
                    try:
                        # 驗證 sensor → contact
                        self._tf_buffer.lookup_transform(
                            SENSOR_FRAME_MAP[finger_id],
                            CONTACT_FRAME_MAP[finger_id],
                            rclpy.time.Time(),
                            timeout=rclpy.duration.Duration(seconds=0.1),
                        )
                        # 驗證 contact → grasped_object
                        self._tf_buffer.lookup_transform(
                            CONTACT_FRAME_MAP[finger_id],
                            "grasped_object",
                            rclpy.time.Time(),
                            timeout=rclpy.duration.Duration(seconds=0.1),
                        )
                    except Exception as e:
                        self.get_logger().warn(
                            f"tf not ready for finger {finger_id}, retrying: {e}"
                        )
                        all_ready = False
                        break  # 有一個失敗就不用再查其他 finger，直接重試整輪
                if all_ready:
                    self.get_logger().info(
                        "All tf frames ready, proceeding to grasping phase."
                    )
                    break
                time.sleep(TF_RETRY_INTERVAL)
            else:
                # while 正常結束代表逾時
                self.get_logger().error("TF frames not ready after timeout, aborting.")
                reaching_task.set_state(TaskState.FAILED)
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.UNKNOWN
                if goal_handle.is_active:
                    goal_handle.abort()
                return result

            time.sleep(1.0) # 讓tf2 buffer建立多一點連續資料

            # reaching_task 是 local 的, 不會被改變指向, 沒有保護問題
            if reaching_task.get_state() == TaskState.DONE:
                result = self._execute_grasping_phase(goal_handle, grasping_task)
                if result.error_code != GraspObject.Result.SUCCESS:
                    self._set_sensor_mode("IDLE")
                return result
            else:
                # 理論上不發生
                self.get_logger().error("Unexpected state after reaching phase")
                self._set_sensor_mode("IDLE")
                reaching_task.set_state(TaskState.FAILED)
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.UNKNOWN
                if goal_handle.is_active:
                    goal_handle.abort()
                return result

        finally:
            self._set_action_running(False)

    # ─────────────────────────────────────────
    #  HandGesture Action
    # ─────────────────────────────────────────
    def _gesture_goal_cb(self, goal_request):
        """"""
        self.get_logger().info(
            f"HandGesture goal received: {goal_request.target_pose_name}"
        )

        if self._get_action_running():
            self.get_logger().warn(
                f"An action execute callback is running, GraspObj action rejected."
            )
            return GoalResponse.REJECT

        if not self._hand.get_hand_online():
            self.get_logger().warn(
                f"Robot_hand is offline, HandGesture action rejected."
            )
            return GoalResponse.REJECT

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
            self._set_action_running(True)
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
            self._set_action_running(True)
            return GoalResponse.ACCEPT
        else:
            self.get_logger().info(
                f"HandGesture action goal rejected, current task state not permitted :"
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
        self.get_logger().info("HandGesture action cancel requested.")
        return CancelResponse.ACCEPT

    def _gesture_execute_cb(self, goal_handle):
        """"""
        try:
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
                    self.get_logger().info(
                        "Non-expected event occured, HandGesture 'RELEASE' aborted for no grasping_task running."
                    )
                    result = ExecuteHandGesture.Result()
                    result.error_code = ExecuteHandGesture.Result.UNKNOWN
                    goal_handle.abort()
                    return result
                else:
                    """"""
                    grasping_task.stop_grasping(
                        TaskState.DONE
                    )  # 只有收到放開指令時, grasp task才會是以Done形式結束
                    self._set_sensor_mode("IDLE")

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

        finally:
            self._set_action_running(False)

    # ─────────────────────────────────────────
    #  Other func.
    # ─────────────────────────────────────────

    def _execute_reaching_phase(
        self, goal_handle, reaching_task: ReachingTask, timeout=7.0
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
        # 啟用感測器
        self._set_sensor_data(None)
        self._set_sensor_mode(reaching_task.command_code)

        time.sleep(2.0)  # 此等待是為了讓有效sensor資料先抓到(測試時用)

        # 同步觸發軌跡命令
        reaching_task.start_motion()
        reaching_task.set_state(TaskState.POS_MOVING)
        self._hand.reset_traj_done(reaching_task.fingers_list)
        time.sleep(0.5)
        # 此等待是為了避免馬上進入下面的判斷, 因為這時回傳的軌跡進度可能是舊的

        period = 1.0 / self.TASK_UPDATE_HZ

        # 等待軌跡完成或取消
        t_start = time.time()
        while reaching_task.get_state() == TaskState.POS_MOVING:
            # 機器手斷線的話提早返回
            if not self._hand.get_hand_online():
                reaching_task.stop_motion(TaskState.FAILED)
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.UNKNOWN
                goal_handle.abort()
                self.get_logger().warn(
                    "Robot hand is offline. Robotic hand traj tracking disabled."
                )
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
            # self.get_logger().info(f"current sensor data :{sensor}")

            stall_levels = [
                self._hand.get_max_stall(fid) for fid in reaching_task.fingers_list
            ]
            is_stalled = any(s > self.STALL_THRESHOLD for s in stall_levels)
            traj_done = self._hand.is_all_traj_done(reaching_task.fingers_list)
            timed_out = time.time() - t_start > timeout

            if sensor is not None and sensor.is_object_deteced and traj_done:
                """軌跡完成且偵測到物體"""
                self.get_logger().info("Reaching task successful")
                reaching_task.set_state(TaskState.DONE)
                return None  # 成功，繼續往 grasping phase
            elif is_stalled:
                """堵轉"""
                self.get_logger().info("Reaching task stalled")
                reaching_task.stop_motion(TaskState.FAILED)  # 設定機器手停止軌跡
                # reaching_task.set_state(TaskState.FAILED)
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.STALLED
                goal_handle.abort()
                return result
            elif timed_out:
                if traj_done:
                    """沒偵測到物體,軌跡完成而且時間也到了"""
                    self.get_logger().info("Reaching task end while grasp is empty")
                    reaching_task.set_state(TaskState.FAILED)
                    result = GraspObject.Result()
                    result.error_code = GraspObject.Result.EMPTY_GRASP
                    goal_handle.abort()
                    return result
                else:
                    """軌跡還沒完成但已經逾時"""
                    self.get_logger().error("Unexpected hand motion timeout.")
                    reaching_task.set_state(TaskState.FAILED)
                    result = GraspObject.Result()
                    result.error_code = GraspObject.Result.UNKNOWN
                    goal_handle.abort()
                    return result
            else:
                """正常移動中，持續等待"""
                # # 回報 feedback
                # feedback = GraspObject.Feedback()
                # feedback.stalled = False  # 可根據實際狀態調整
                # goal_handle.publish_feedback(feedback)
            time.sleep(period)

    def _execute_grasping_phase(
        self, goal_handle, grasping_task: GraspingTask, timeout=3.0
    ) -> GraspObject.Result:
        """"""
        # ── Phase 2: 力量控制 + 夾取判斷 ──────

        self._set_current_grasping_task(grasping_task)

        # 啟用timer計算
        sensor = self._get_sensor_data()
        if sensor is None or not sensor.is_object_deteced:
            self.get_logger().info("Sensor data unavailable, GraspObj action aborted.")
            grasping_task.stop_grasping(TaskState.FAILED)
            result = GraspObject.Result()
            result.error_code = GraspObject.Result.GRASPING_INVALID
            goal_handle.abort()
            return result
        self.get_logger().debug("Sensor data available, starting force timer")
        grasping_task.set_force_ctrl_active(True)
        grasping_task.set_state(TaskState.FORCE_CTRLING)

        # 等待 tf2 ready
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
            # ── 檢查是否已被 force timer 判定為異常（例如 joint deviation）並外部終止 ──
            # 這個檢查必須放在最前面：一旦 task 已進入 terminal state，
            # 後面的 hand_online / cancel / sensor 判斷都不再有意義
            if grasping_task.is_terminal():
                self.get_logger().warn(
                    f"Grasping task terminated externally during action execution "
                    f"(state={grasping_task.get_state()}), aborting action."
                )
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.GRASPING_INVALID
                if goal_handle.is_active:
                    goal_handle.abort()
                return result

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
    ) -> Optional[ExecuteHandGesture.Result]:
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
        time.sleep(0.5)
        self._hand.reset_traj_done(gesture_task.fingers_list)

        # 等待軌跡完成
        period = 1.0 / self.TASK_UPDATE_HZ

        t_start = time.time()
        while gesture_task.get_state() == TaskState.POS_MOVING:

            if not self._hand.get_hand_online():
                gesture_task.stop_motion(TaskState.FAILED)
                self.get_logger().warn(
                    f"Robot_hand is offline, HandGesture action aborted."
                )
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
            # print(f"traj_done: {traj_done}")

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
                gesture_task.stop_motion(TaskState.FAILED)  # 設定機器手停止軌跡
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
                self.get_logger().error("Unexpected hand motion timeout.")
                gesture_task.set_state(TaskState.FAILED)
                result = ExecuteHandGesture.Result()
                result.error_code = ExecuteHandGesture.Result.UNKNOWN
                goal_handle.abort()
                return result

    def _set_sensor_mode(self, mode: str) -> bool:

        if not self._sensor_mode_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().warn("SensorSetting service not available.")
            return False

        req = SensorSetting.Request()

        mode_val = SENSOR_MODE_MAP.get(mode)
        if mode_val is None:
            self.get_logger().warn(f"Unknown sensor mode: {mode}, defaulting to IDLE")
            mode_val = SensorSetting.Request.IDLE

        req.sensor_mode = mode_val

        future = self._sensor_mode_client.call_async(req)

        timeout = 2.0
        t_start = time.time()
        while not future.done():
            if time.time() - t_start > timeout:
                self.get_logger().warn("SensorSetting service call timeout.")
                return False
            time.sleep(0.01)

        if future.result() is not None and future.result().success:
            self.get_logger().debug(f"Sensor mode set to {mode}")
            return True
        else:
            self.get_logger().warn("SensorSetting service call failed.")
            return False

    def _make_tf(
        self, header_frame: str, child_frame: str, poseular: np.ndarray
    ) -> TransformStamped:
        tf = tr.poseuler_to_hmat(poseular, "ZYX")
        pos, quat = tr.hmat_to_pos_quat(tf)  # 確認 quat 順序是 (w, x, y, z)
        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = header_frame
        t.child_frame_id = child_frame
        t.transform.translation.x = float(pos[0])
        t.transform.translation.y = float(pos[1])
        t.transform.translation.z = float(pos[2])
        t.transform.rotation.w = float(quat[0])
        t.transform.rotation.x = float(quat[1])
        t.transform.rotation.y = float(quat[2])
        t.transform.rotation.z = float(quat[3])
        return t

    def _publish_transforms(
        self, header_frame: str, child_frame: str, poseular: np.ndarray
    ):
        """發布固定不動的變換，初始化時只呼叫一次"""

        t = self._make_tf(header_frame, child_frame, poseular)
        self._tf_broadcaster.sendTransform(t)

    def robot_hand_init(self):
        for finger_id in FingerID:
            self._hand.set_finger_mode(finger_id, FingerMode.IDLE)
            self._hand.set_mode_trigger({finger_id: True})

        self._hand.set_finger_state_resp_freq(
            {fid: True for fid in FingerID}, self.FINGER_FDK_HZ
        )
        self._hand.set_joint_state_resp_freq(
            {fid: True for fid in FingerID}, self.JOINT_FDK_HZ
        )
        self._hand.set_tf_PSens_resp_freq({fid: False for fid in FingerID}, 0.0)

    def robot_hand_deinit(self):
        for finger_id in FingerID:
            self._hand.set_finger_mode(finger_id, FingerMode.IDLE)
            self._hand.set_mode_trigger({finger_id: True})

        self._hand.set_finger_state_resp_freq({fid: False for fid in FingerID}, 0.0)
        self._hand.set_joint_state_resp_freq({fid: False for fid in FingerID}, 0.0)
        self._hand.set_tf_PSens_resp_freq({fid: False for fid in FingerID}, 0.0)

    def _link_watchdog_cb(self):
        """
        離線時持續 ping,一旦 ping 成功就重新初始化機器手。
        涵蓋兩種情境：
        1. RPi 先開機，等手上線
        2. 運行中手斷線後又重新上電
        兩者共用同一套 reinit 邏輯，_reinit_lock 避免 watchdog 重入時重複 init。
        """
        if self._hand.get_hand_online():
            return  # 在線時的斷線判斷交給 _can_read_loop 的 timeout 機制

        if not self._reinit_lock.acquire(blocking=False):
            return  # 上一輪 reinit 還沒跑完，這輪先跳過

        try:
            if self._hand.ping(timeout=0.5):
                self.get_logger().info("Hand ping succeeded, reinitializing...")
                self.robot_hand_init()
                self._hand.set_hand_online(True)
                self.get_logger().info("Robot hand back online after reinit.")
        finally:
            self._reinit_lock.release()

    # ─────────────────────────────────────────
    #  shutdown func.
    # ─────────────────────────────────────────
    def shutdown(self):
        print("Shutting down HandControl node...")
        # # 對機器手發出 idle 指示
        # for finger_id in FingerID:
        #     self._hand.set_finger_mode(finger_id, FingerMode.IDLE)
        #     self._hand.set_mode_trigger({finger_id: True})

        # self._hand.set_finger_state_resp_freq(
        #     {fid: False for fid in FingerID}, self.FINGER_FDK_HZ
        # )
        # self._hand.set_joint_state_resp_freq(
        #     {fid: False for fid in FingerID}, self.JOINT_FDK_HZ
        # )

        # 停止 Force Timer
        grasping_task = self._get_current_grasping_task()
        if grasping_task is not None:
            #     grasping_task.set_force_ctrl_active(False)
            grasping_task.stop_grasping(TaskState.FAILED)

        self.robot_hand_deinit()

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

    # # 等待機器手上線，最多等 OFFLINE_TIMEOUT 秒
    # hand_control.get_logger().info("Waiting for robot hand to come online...")
    # t_start = time.time()
    # while not hand_control._hand.get_hand_online():
    #     if time.time() - t_start > HandControl.OFFLINE_TIMEOUT:
    #         hand_control.get_logger().error(
    #             "Robot hand did not come online, shutting down."
    #         )
    #         hand_control.shutdown()
    #         hand_control.destroy_node()
    #         rclpy.shutdown()
    #         return
    #     time.sleep(0.1)
    # hand_control.get_logger().info("Robot hand online, starting node.")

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
