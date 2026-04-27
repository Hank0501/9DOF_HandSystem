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
from robot_interfaces.action import GraspObject, ExecuteHandGesture
from sensor_msgs.msg import JointState  # 替換成你實際的sensor msg type
from geometry_msgs.msg import Pose
from robot_hand import RobotHand, FingerID, FingerMode, JointID
import asyncio


# ─────────────────────────────────────────────
#  Task 基底類別
# ─────────────────────────────────────────────
class TaskState(Enum):
    IDLE = auto()
    POS_MOVING = auto()
    FORCE_CTRLING = auto()
    DONE = auto()
    FAILED = auto()
    CANCELLED = auto()


class BaseTask:
    def __init__(self, robot_hand: RobotHand):
        self.hand = robot_hand
        self.state = TaskState.IDLE
        self._lock = threading.Lock()  # 保護 Task 物件內部屬性的一致性

    def is_terminal(self) -> bool:
        return self.state in (TaskState.DONE, TaskState.FAILED, TaskState.CANCELLED)

    def request_cancel(self):
        with self._lock:
            if not self.is_terminal():
                self.state = TaskState.CANCELLED

    def get_state(self) -> TaskState:
        with self._lock:
            return self.state


# ─────────────────────────────────────────────
#  GraspTask
# ─────────────────────────────────────────────
@dataclass
class JointTrajectory:
    pos: list[float]  # rad
    vel: list[float]  # rad/s
    time: list[float]  # seconds


@dataclass
class FingerTrajectory:
    joints: dict[JointID, JointTrajectory]


@dataclass
class GraspTrajectory:
    fingers: dict[FingerID, FingerTrajectory]


# 夾取動作對應的目標角度表（依實際填入）
# 巢狀字典
REACHING_TRAJ_TABLE: dict[str, GraspTrajectory] = {
    "connector_A": GraspTrajectory(
        fingers={
            FingerID.THUMB: FingerTrajectory(
                joints={
                    JointID.JOINT1: JointTrajectory(
                        pos=[0.5, 0.6, 0.7],
                        vel=[0.0, 0.0, 0.0],
                        time=[1.0, 2.0, 3.0],
                    ),
                    JointID.JOINT2: JointTrajectory(
                        pos=[0.5, 0.6, 0.7],
                        vel=[0.0, 0.0, 0.0],
                        time=[1.0, 2.0, 3.0],
                    ),
                }
            ),
            FingerID.INDEX: FingerTrajectory(
                joints={
                    JointID.JOINT1: JointTrajectory(
                        pos=[0.5, 0.6, 0.7],
                        vel=[0.0, 0.0, 0.0],
                        time=[1.0, 2.0, 3.0],
                    ),
                    JointID.JOINT2: JointTrajectory(
                        pos=[0.5, 0.6, 0.7],
                        vel=[0.0, 0.0, 0.0],
                        time=[1.0, 2.0, 3.0],
                    ),
                }
            ),
            FingerID.MIDDLE: FingerTrajectory(
                joints={
                    JointID.JOINT1: JointTrajectory(
                        pos=[0.5, 0.6, 0.7],
                        vel=[0.0, 0.0, 0.0],
                        time=[1.0, 2.0, 3.0],
                    ),
                    JointID.JOINT2: JointTrajectory(
                        pos=[0.5, 0.6, 0.7],
                        vel=[0.0, 0.0, 0.0],
                        time=[1.0, 2.0, 3.0],
                    ),
                }
            ),
        }
    ),
}


class ReachingTask(BaseTask):
    """
    GraspObj.action 對應的任務類別。
    force timer 結束後仍可繼續呼叫 compute_and_send_force()。
    """

    def __init__(
        self,
        logger,
        robot_hand: RobotHand,
        command_code: str,
        finger_list: list[FingerID],
    ):
        super().__init__(robot_hand)
        self.logger = logger
        self.command_code = command_code
        self.traj_cmd = REACHING_TRAJ_TABLE.get(command_code)
        self.fingers_list = finger_list

    # ── Phase 1: 位置移動 ─────────────────────

    def start_pos_phase(self) -> bool:
        """根據 command_code 將軌跡寫入機器手"""
        if self.traj_cmd is None:
            self.logger.debug("traj_cmd not found")
            return False
        for finger_id, finger_traj in self.traj_cmd.fingers.items():
            for joint_id, joint_traj in finger_traj.joints.items():
                for i in range(len(joint_traj.time)):
                    self.hand.set_pos_command(
                        finger_id=finger_id,
                        joint_id=joint_id,
                        time=joint_traj.time[i],
                        position=joint_traj.pos[i],
                        velocity=joint_traj.vel[i],
                    )
                    time.sleep(0.01)  # 等待 10ms
                    self.logger.debug("pos_command sent")
        return True

    def check_pos_done(self) -> bool:
        """回傳是否所有目標手指軌跡完成"""
        return self.hand.is_all_traj_done(self.fingers_list)

    # def transition_to_force(self):
    #     for fid in self.grasp_fingers_list:
    #         self.hand.set_finger_mode(fid, FingerMode.FORCE)
    #     with self._lock:
    #         self.state = TaskState.FORCE_CTRL
    #         self.force_ctrl_active = True


# ─────────────────────────────────────────────
#  GraspingTask
# ─────────────────────────────────────────────


class GraspingTask(BaseTask):
    def __init__(
        self,
        logger,
        robot_hand: RobotHand,
        finger_list: list[FingerID],
        hold_effort: float,
    ):
        super().__init__(robot_hand)
        self.logger = logger
        self.finger_list = finger_list
        self.hold_effort = hold_effort
        self.force_ctrl_active = False
        self.error_code = False
        self.grasp_success = False
        self.tcp_offset = Pose()

    def compute_and_send_force(self, sensor_data=None):
        """
        由 force timer 定期呼叫。
        即使 GraspObj action 已返回，只要 force_ctrl_active=True 就繼續執行。
        """
        if not self.force_ctrl_active:
            return
        for fid in self.finger_list:
            fs = self.hand.get_finger_state(fid)
            # TODO: 依據 fs.force_feedback 與 sensor_data 計算最佳力量
            # 這裡簡單維持 hold_effort
            target_force = self._calc_target_force(fid, fs, sensor_data)
            self.hand.set_wrench_f(fid, target_force, 0.0, 0.0)
            if self.logger:
                self.logger.debug(f"Set force for {fid}: {target_force}")

    def _calc_target_force(self, fid: FingerID, fs, sensor_data) -> float:
        # Placeholder：限制在 hold_effort 內
        return min(self.hold_effort, getattr(fs, "force_feedback", 0.0) + 0.5)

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
            self.error_code = GraspObject.Result.EMPTY_GRASP
        return contact_ok


# ─────────────────────────────────────────────
#  GestureTask
# ─────────────────────────────────────────────

# GESTURE_TABLE: dict[str, dict[FingerID, float]] = {
#     "HOME": {fid: 0.0 for fid in FingerID},
#     "FULLY_OPEN": {fid: 1.0 for fid in FingerID},
#     "PRE_GRASP": {FingerID.THUMB: 0.3, FingerID.INDEX: 0.3},
#     "RELEASE": {fid: 1.0 for fid in FingerID},
# }


# class GestureTask(BaseTask):

#     def __init__(self, robot_hand: RobotHand, target_pose_name: str):
#         super().__init__(robot_hand)
#         self.target_pose_name = target_pose_name
#         self.targets = GESTURE_TABLE.get(target_pose_name, {})
#         self.error_code = ExeHandGesture.Result.SUCCESS
#         self.target_fingers = list(self.targets.keys())

#     def start(self) -> bool:
#         if not self.targets:
#             self.error_code = ExeHandGesture.Result.COMMAND_REJECTED
#             self.state = TaskState.FAILED
#             return False
#         for fid, angle in self.targets.items():
#             self.hand.set_finger_mode(fid, FingerMode.POS)
#             self.hand.set_pos_command(fid, angle)
#         with self._lock:
#             self.state = TaskState.POS_MOVING
#         return True

#     def check_done(self) -> bool:
#         return self.hand.is_all_traj_done(self.target_fingers)
