#!/usr/bin/env python3
"""
handCtrl_node.py
RPI_HAND 的核心控制節點
"""

import rclpy
import threading
import time
from rclpy.node import Node
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from enum import Enum, auto
from dataclasses import dataclass, field
from typing import Optional
import struct

# Action / Message imports (假設已定義好)
from hand_interfaces.action import GraspObj, ExeHandGesture
from sensor_msgs.msg import JointState  # 替換成你實際的sensor msg type
from geometry_msgs.msg import Pose


# ─────────────────────────────────────────────
#  CAN 通訊常數
# ─────────────────────────────────────────────
class FingerMode(Enum):
    IDLE = 0
    POS = 1
    FORCE = 2


class FingerID(Enum):
    THUMB = 0
    INDEX = 1
    MIDDLE = 2
    RING = 3
    PINKY = 4


# CAN Frame ID 定義（依你的協議填）
CAN_ID_SET_MODE = 0x100
CAN_ID_SET_POS_CMD = 0x200
CAN_ID_SET_FORCE_CMD = 0x300
CAN_ID_STATUS_BASE = 0x400  # 0x400 + finger_id


# ─────────────────────────────────────────────
#  手指狀態 dataclass
# ─────────────────────────────────────────────
@dataclass
class FingerState:
    mode: FingerMode = FingerMode.IDLE
    joint_angle: float = 0.0  # rad
    traj_progress: float = 0.0  # 0.0 ~ 1.0
    force_feedback: float = 0.0  # N
    traj_done: bool = False


# ─────────────────────────────────────────────
#  RobotHand：狀態儲存 + CAN通訊
# ─────────────────────────────────────────────
class RobotHand:
    """
    持有所有手指狀態，提供CAN讀寫介面。
    所有公開屬性的讀寫都受 _lock 保護。
    """

    def __init__(self, can_channel: str = "can0"):
        self._lock = threading.Lock()
        self.fingers: dict[FingerID, FingerState] = {
            fid: FingerState() for fid in FingerID
        }
        # CAN socket（linux socketcan）
        import socket

        self._sock = socket.socket(socket.PF_CAN, socket.SOCK_RAW, socket.CAN_RAW)
        self._sock.bind((can_channel,))
        self._sock.settimeout(1.0)

    # ── CAN 原始讀寫 ──────────────────────────

    def can_read_frame(self) -> Optional[tuple[int, bytes]]:
        """Blocking read，timeout 1s。回傳 (can_id, data) 或 None"""
        try:
            frame = self._sock.recv(16)
            can_id = struct.unpack_from("<I", frame, 0)[0] & 0x1FFFFFFF
            dlc = frame[4]
            data = frame[8 : 8 + dlc]
            return can_id, data
        except TimeoutError:
            return None

    def can_send_frame(self, can_id: int, data: bytes):
        dlc = len(data)
        frame = struct.pack("<IB3x8s", can_id, dlc, data.ljust(8, b"\x00"))
        self._sock.send(frame)

    # ── 狀態更新（由CAN read thread呼叫）──────

    def update_from_can(self, can_id: int, data: bytes):
        """解析STM回傳的CAN封包，更新對應手指狀態"""
        if not (CAN_ID_STATUS_BASE <= can_id < CAN_ID_STATUS_BASE + len(FingerID)):
            return
        finger_id = FingerID(can_id - CAN_ID_STATUS_BASE)
        # 解析格式：[mode(1), angle_x100(2), traj_progress_x100(2), force_x10(2), traj_done(1)]
        if len(data) < 8:
            return
        mode_val, angle_raw, traj_raw, force_raw, done = struct.unpack_from(
            "<BhhHB", data
        )
        with self._lock:
            fs = self.fingers[finger_id]
            fs.mode = FingerMode(mode_val)
            fs.joint_angle = angle_raw / 100.0
            fs.traj_progress = traj_raw / 100.0
            fs.force_feedback = force_raw / 10.0
            fs.traj_done = bool(done)

    def get_finger_state(self, finger_id: FingerID) -> FingerState:
        """Thread-safe 取得手指狀態的副本"""
        with self._lock:
            fs = self.fingers[finger_id]
            return FingerState(
                mode=fs.mode,
                joint_angle=fs.joint_angle,
                traj_progress=fs.traj_progress,
                force_feedback=fs.force_feedback,
                traj_done=fs.traj_done,
            )

    # ── 控制命令 ──────────────────────────────

    def set_finger_mode(self, finger_id: FingerID, mode: FingerMode):
        data = struct.pack("<BB", finger_id.value, mode.value)
        self.can_send_frame(CAN_ID_SET_MODE | finger_id.value, data)

    def set_pos_command(self, finger_id: FingerID, target_angle: float):
        """target_angle in rad"""
        data = struct.pack("<Bh", finger_id.value, int(target_angle * 100))
        self.can_send_frame(CAN_ID_SET_POS_CMD | finger_id.value, data)

    def set_force_command(self, finger_id: FingerID, force: float):
        """force in N"""
        data = struct.pack("<BH", finger_id.value, int(force * 10))
        self.can_send_frame(CAN_ID_SET_FORCE_CMD | finger_id.value, data)

    def set_all_fingers_mode(self, mode: FingerMode):
        for fid in FingerID:
            self.set_finger_mode(fid, mode)

    def is_all_traj_done(self, finger_ids: list[FingerID]) -> bool:
        with self._lock:
            return all(self.fingers[fid].traj_done for fid in finger_ids)


# ─────────────────────────────────────────────
#  Task 基底類別
# ─────────────────────────────────────────────
class TaskState(Enum):
    IDLE = auto()
    POS_MOVING = auto()
    FORCE_CTRL = auto()
    DONE = auto()
    FAILED = auto()
    CANCELLED = auto()


class BaseTask:
    def __init__(self, robot_hand: RobotHand):
        self.hand = robot_hand
        self.state = TaskState.IDLE
        self._lock = threading.Lock()

    def is_terminal(self) -> bool:
        return self.state in (TaskState.DONE, TaskState.FAILED, TaskState.CANCELLED)

    def request_cancel(self):
        with self._lock:
            if not self.is_terminal():
                self.state = TaskState.CANCELLED


# ─────────────────────────────────────────────
#  GraspTask
# ─────────────────────────────────────────────

# 夾取動作對應的目標角度表（依實際填入）
GRASP_POS_TABLE: dict[str, dict[FingerID, float]] = {
    "connector_A": {FingerID.THUMB: 0.5, FingerID.INDEX: 0.6, FingerID.MIDDLE: 0.0},
    "fan": {FingerID.THUMB: 0.8, FingerID.INDEX: 0.9, FingerID.MIDDLE: 0.5},
    "grasping": {},  # 持續夾取，不重新走軌跡
}


class GraspTask(BaseTask):
    """
    GraspObj.action 對應的任務類別。
    force timer 結束後仍可繼續呼叫 compute_and_send_force()。
    """

    def __init__(self, robot_hand: RobotHand, command_code: str, max_effort: float):
        super().__init__(robot_hand)
        self.command_code = command_code
        self.max_effort = max_effort
        self.grasp_fingers = list(GRASP_POS_TABLE.get(command_code, {}).keys())
        self.error_code = GraspObj.Result.SUCCESS
        self.tcp_offset = Pose()
        self.grasp_success = False

        # 力量控制持續進行的 flag（即使action結束）
        self.force_ctrl_active = False

    # ── Phase 1: 位置移動 ─────────────────────

    def start_pos_phase(self):
        targets = GRASP_POS_TABLE.get(self.command_code, {})
        if not targets:
            # grasping 類型直接跳force
            self.state = TaskState.FORCE_CTRL
            self.force_ctrl_active = True
            return
        for fid, angle in targets.items():
            self.hand.set_finger_mode(fid, FingerMode.POS)
            self.hand.set_pos_command(fid, angle)
        with self._lock:
            self.state = TaskState.POS_MOVING

    def check_pos_done(self) -> bool:
        """回傳是否所有目標手指軌跡完成"""
        return self.hand.is_all_traj_done(self.grasp_fingers)

    def transition_to_force(self):
        for fid in self.grasp_fingers:
            self.hand.set_finger_mode(fid, FingerMode.FORCE)
        with self._lock:
            self.state = TaskState.FORCE_CTRL
            self.force_ctrl_active = True

    # ── Phase 2: 力量控制（action結束後繼續）──

    def compute_and_send_force(self, sensor_data=None):
        """
        由 force_timer 定期呼叫。
        即使 GraspObj action 已返回，只要 force_ctrl_active=True 就繼續執行。
        """
        if not self.force_ctrl_active:
            return
        for fid in self.grasp_fingers:
            fs = self.hand.get_finger_state(fid)
            # TODO: 依據 fs.force_feedback 與 sensor_data 計算最佳力量
            # 簡單範例：PID 或 impedance control
            target_force = self._calc_target_force(fid, fs, sensor_data)
            self.hand.set_force_command(fid, target_force)

    def _calc_target_force(self, fid: FingerID, fs: FingerState, sensor_data) -> float:
        # Placeholder：限制在 max_effort 內
        return min(self.max_effort, fs.force_feedback + 0.5)

    # ── Phase 3: 夾取成功判斷 ─────────────────

    def evaluate_grasp(self, sensor_data) -> bool:
        """
        利用 sensor_topic 資料判斷是否夾取成功。
        回傳 True = 成功，False = 失敗（stalled / empty）
        """
        if sensor_data is None:
            return False
        # TODO: 實作你的感測器判斷邏輯
        # 範例：檢查接觸力是否超過閾值
        contact_ok = True  # sensor_data.contact_force > THRESHOLD
        if not contact_ok:
            self.error_code = GraspObj.Result.EMPTY_GRASP
        return contact_ok


# ─────────────────────────────────────────────
#  GestureTask
# ─────────────────────────────────────────────

GESTURE_TABLE: dict[str, dict[FingerID, float]] = {
    "HOME": {fid: 0.0 for fid in FingerID},
    "FULLY_OPEN": {fid: 1.0 for fid in FingerID},
    "PRE_GRASP": {FingerID.THUMB: 0.3, FingerID.INDEX: 0.3},
    "RELEASE": {fid: 1.0 for fid in FingerID},
}


class GestureTask(BaseTask):

    def __init__(self, robot_hand: RobotHand, target_pose_name: str):
        super().__init__(robot_hand)
        self.target_pose_name = target_pose_name
        self.targets = GESTURE_TABLE.get(target_pose_name, {})
        self.error_code = ExeHandGesture.Result.SUCCESS
        self.target_fingers = list(self.targets.keys())

    def start(self) -> bool:
        if not self.targets:
            self.error_code = ExeHandGesture.Result.COMMAND_REJECTED
            self.state = TaskState.FAILED
            return False
        for fid, angle in self.targets.items():
            self.hand.set_finger_mode(fid, FingerMode.POS)
            self.hand.set_pos_command(fid, angle)
        with self._lock:
            self.state = TaskState.POS_MOVING
        return True

    def check_done(self) -> bool:
        return self.hand.is_all_traj_done(self.target_fingers)


# ─────────────────────────────────────────────
#  HandCtrlNode
# ─────────────────────────────────────────────
class HandCtrlNode(Node):

    TASK_UPDATE_HZ = 20.0  # task狀態檢查頻率
    FORCE_CTRL_HZ = 50.0  # 力量命令發送頻率

    def __init__(self):
        super().__init__("hand_ctrl_node")
        self._cb_group = ReentrantCallbackGroup()

        # ── RobotHand ────────────────────────
        self.hand = RobotHand(can_channel="can0")

        # ── Sensor ───────────────────────────
        self._sensor_data = None
        self._sensor_lock = threading.Lock()
        self.create_subscription(
            JointState,  # 替換成你的 sensor msg type
            "sensor_topic",
            self._sensor_cb,
            10,
            callback_group=self._cb_group,
        )

        # ── Action Servers ────────────────────
        self._grasp_server = ActionServer(
            self,
            GraspObj,
            "grasp_obj",
            goal_callback=self._grasp_goal_cb,
            cancel_callback=self._grasp_cancel_cb,
            execute_callback=self._grasp_execute_cb,
            callback_group=self._cb_group,
        )
        self._gesture_server = ActionServer(
            self,
            ExeHandGesture,
            "exe_hand_gesture",
            goal_callback=self._gesture_goal_cb,
            cancel_callback=self._gesture_cancel_cb,
            execute_callback=self._gesture_execute_cb,
            callback_group=self._cb_group,
        )

        # ── Task 持有 ─────────────────────────
        # GraspTask 結束後繼續存活，所以放在 node 層級
        self._current_grasp_task: Optional[GraspTask] = None
        self._task_lock = threading.Lock()

        # ── Timers ───────────────────────────
        # 力量命令 timer（常駐，靠 task 的 force_ctrl_active 控制是否真正發送）
        self._force_timer = self.create_timer(
            1.0 / self.FORCE_CTRL_HZ,
            self._force_timer_cb,
            callback_group=self._cb_group,
        )

        # ── CAN Read 執行緒 ───────────────────
        self._can_thread = threading.Thread(target=self._can_read_loop, daemon=True)
        self._can_thread.start()

        self.get_logger().info("HandCtrlNode ready.")

    # ─────────────────────────────────────────
    #  CAN Read Loop（獨立執行緒，blocking）
    # ─────────────────────────────────────────
    def _can_read_loop(self):
        self.get_logger().info("CAN read thread started.")
        while rclpy.ok():
            result = self.hand.can_read_frame()
            if result is not None:
                can_id, data = result
                self.hand.update_from_can(can_id, data)

    # ─────────────────────────────────────────
    #  Sensor Callback
    # ─────────────────────────────────────────
    def _sensor_cb(self, msg):
        with self._sensor_lock:
            self._sensor_data = msg

    def _get_sensor_data(self):
        with self._sensor_lock:
            return self._sensor_data

    # ─────────────────────────────────────────
    #  Force Timer（常駐）
    # ─────────────────────────────────────────
    def _force_timer_cb(self):
        with self._task_lock:
            task = self._current_grasp_task
        if task is None:
            return
        sensor = self._get_sensor_data()
        task.compute_and_send_force(sensor)

    # ─────────────────────────────────────────
    #  GraspObj Action
    # ─────────────────────────────────────────
    def _grasp_goal_cb(self, goal_request):
        self.get_logger().info(f"GraspObj goal received: {goal_request.command_code}")
        return GoalResponse.ACCEPT

    def _grasp_cancel_cb(self, goal_handle):
        self.get_logger().info("GraspObj cancel requested.")
        return CancelResponse.ACCEPT

    async def _grasp_execute_cb(self, goal_handle):
        goal = goal_handle.request
        self.get_logger().info(f"Executing GraspObj: {goal.command_code}")

        task = GraspTask(self.hand, goal.command_code, goal.max_effort)
        with self._task_lock:
            # 停止舊的力量控制
            if self._current_grasp_task:
                self._current_grasp_task.force_ctrl_active = False
            self._current_grasp_task = task

        # ── Phase 1: 位置模式移動 ─────────────
        task.start_pos_phase()

        rate_hz = self.TASK_UPDATE_HZ
        period = 1.0 / rate_hz

        # 等待軌跡完成或取消
        while task.state == TaskState.POS_MOVING:
            if goal_handle.is_cancel_requested:
                task.request_cancel()
                goal_handle.canceled()
                result = GraspObj.Result()
                result.error_code = GraspObj.Result.CANCELLED
                return result

            if task.check_pos_done():
                task.transition_to_force()
                break

            # Feedback
            feedback = GraspObj.Feedback()
            feedback.stalled = False
            goal_handle.publish_feedback(feedback)
            time.sleep(period)

        # ── Phase 2: 力量控制 + 夾取判斷 ──────
        # force_timer 已在跑，這裡只需等待感測器確認
        GRASP_EVAL_TIMEOUT = 3.0  # sec
        t_start = time.time()
        success = False

        while time.time() - t_start < GRASP_EVAL_TIMEOUT:
            if goal_handle.is_cancel_requested:
                task.request_cancel()
                goal_handle.canceled()
                result = GraspObj.Result()
                result.error_code = GraspObj.Result.CANCELLED
                return result

            sensor = self._get_sensor_data()
            if task.evaluate_grasp(sensor):
                success = True
                break

            feedback = GraspObj.Feedback()
            feedback.stalled = False
            goal_handle.publish_feedback(feedback)
            time.sleep(period)

        # ── 返回結果（force_ctrl_active 繼續為 True）
        task.state = TaskState.DONE
        result = GraspObj.Result()
        if success:
            result.error_code = GraspObj.Result.SUCCESS
            result.tcp_offset = task.tcp_offset
        else:
            result.error_code = task.error_code
            task.force_ctrl_active = False  # 失敗則停止力量控制

        goal_handle.succeed()
        self.get_logger().info(
            f"GraspObj done, error_code={result.error_code}, "
            f"force_ctrl_active={task.force_ctrl_active}"
        )
        return result

    # ─────────────────────────────────────────
    #  ExeHandGesture Action
    # ─────────────────────────────────────────
    def _gesture_goal_cb(self, goal_request):
        self.get_logger().info(f"ExeHandGesture goal: {goal_request.target_pose_name}")
        return GoalResponse.ACCEPT

    def _gesture_cancel_cb(self, goal_handle):
        return CancelResponse.ACCEPT

    async def _gesture_execute_cb(self, goal_handle):
        goal = goal_handle.request
        task = GestureTask(self.hand, goal.target_pose_name)

        if not task.start():
            result = ExeHandGesture.Result()
            result.error_code = ExeHandGesture.Result.COMMAND_REJECTED
            goal_handle.succeed()
            return result

        period = 1.0 / self.TASK_UPDATE_HZ

        while task.state == TaskState.POS_MOVING:
            if goal_handle.is_cancel_requested:
                task.request_cancel()
                goal_handle.canceled()
                result = ExeHandGesture.Result()
                result.error_code = ExeHandGesture.Result.CANCELLED
                return result

            if task.check_done():
                task.state = TaskState.DONE
                break

            time.sleep(period)

        result = ExeHandGesture.Result()
        result.error_code = task.error_code
        goal_handle.succeed()
        self.get_logger().info(f"ExeHandGesture done: {goal.target_pose_name}")
        return result


# ─────────────────────────────────────────────
#  Main
# ─────────────────────────────────────────────
def main(args=None):
    rclpy.init(args=args)
    node = HandCtrlNode()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    try:
        executor.spin()
    finally:
        node.destroy_node()
        # 補上自己的suhtdown
        rclpy.shutdown()


if __name__ == "__main__":
    main()
