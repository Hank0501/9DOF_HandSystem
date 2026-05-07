import threading
import time
import math
from enum import Enum, auto
from dataclasses import dataclass
import numpy as np
from dm_robotics.transformations import transformations as tr

from geometry_msgs.msg import Pose
from robot_hand.hand_driver import RobotHand, FingerID, JointID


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
        with self._lock:
            return self.state in (TaskState.DONE, TaskState.FAILED, TaskState.CANCELLED)

    def request_cancel(self):
        with self._lock:
            if self.state not in (
                TaskState.DONE,
                TaskState.FAILED,
                TaskState.CANCELLED,
            ):
                self.state = TaskState.CANCELLED

    def get_state(self) -> TaskState:
        with self._lock:
            return self.state

    def set_state(self, new_state: TaskState):
        with self._lock:
            self.state = new_state


# ─────────────────────────────────────────────
#  GraspTask
# ─────────────────────────────────────────────
@dataclass
class JointTrajectory:
    pos: list[float]  # deg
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
                        pos=[90.0],
                        vel=[0.0],
                        time=[1.5],
                    ),
                    JointID.JOINT2: JointTrajectory(
                        pos=[0.0, 56.67],
                        vel=[0.0, 0.0],
                        time=[1.5, 3.0],
                    ),
                    JointID.JOINT3: JointTrajectory(
                        pos=[0.0, -5.72],
                        vel=[0.0, 0.0],
                        time=[1.5, 3.30],
                    ),
                }
            ),
            FingerID.MIDDLE: FingerTrajectory(
                joints={
                    JointID.JOINT1: JointTrajectory(
                        pos=[30],
                        vel=[0.0],
                        time=[1.5],
                    ),
                    JointID.JOINT2: JointTrajectory(
                        pos=[0.0, 58.27],
                        vel=[0.0, 0.0],
                        time=[1.5, 3.0],
                    ),
                    JointID.JOINT3: JointTrajectory(
                        pos=[0.0, 16.79],
                        vel=[0.0, 0.0],
                        time=[1.5, 3.0],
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
    ):
        super().__init__(robot_hand)
        self.logger = logger
        self.command_code = command_code
        self.traj_cmd = REACHING_TRAJ_TABLE.get(command_code)
        self.fingers_list = list(REACHING_TRAJ_TABLE[command_code].fingers.keys())
        self.logger.debug("ReachingTask initialized")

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
                        position=joint_traj.pos[i] * math.pi / 180.0,
                        velocity=joint_traj.vel[i],
                    )
                    time.sleep(0.01)  # 等待 10ms
                    self.logger.debug("pos_command sent")
        return True

    def check_pos_done(self) -> bool:
        """回傳是否所有目標手指軌跡完成"""
        return self.hand.is_all_traj_done(self.fingers_list)


# ─────────────────────────────────────────────
#  GraspingTask
# ─────────────────────────────────────────────


class GraspingTask(BaseTask):
    def __init__(
        self,
        logger,
        command_code: str,
        robot_hand: RobotHand,
        finger_list: list[FingerID],
        hold_effort: float,
    ):
        super().__init__(robot_hand)
        self.logger = logger
        self.command_code = command_code
        self.finger_list = finger_list
        self.hold_effort = hold_effort
        self.force_ctrl_active = False
        self.error_code = False
        self.grasp_success = False
        self.tcp_offset = Pose()
        self.logger.debug("GraspingTask initialized")

    def set_force_ctrl_active(self, value: bool):
        with self._lock:
            self.force_ctrl_active = value

    def get_force_ctrl_active(self) -> bool:
        with self._lock:
            return self.force_ctrl_active

    def compute_and_send_force(self, sensor_data=None):
        """
        由 force timer 定期呼叫。
        即使 GraspObj action 已返回，只要 force_ctrl_active=True 就繼續執行。
        """
        with self._lock:
            if not self.force_ctrl_active:
                return

        thumb_fs = self.hand.get_finger_state(FingerID.THUMB)
        middle_fs = self.hand.get_finger_state(FingerID.MIDDLE)

        # from sensor
        # note the order
        pose_eular_ThumbSensC = np.array(
            [
                sensor_data.tf_sensc_x,
                sensor_data.tf_sensc_y,
                sensor_data.tf_sensc_z,
                sensor_data.tf_sensc_yaw,
                sensor_data.tf_sensc_pitch,
                sensor_data.tf_sensc_roll,
            ]
        )

        thumb_tf_SensC = tr.poseuler_to_hmat(pose_eular_ThumbSensC, "ZYX")

        thumb_tf_PSens = tr.pos_quat_to_hmat(
            thumb_fs.tf_PSens[0:3], thumb_fs.tf_PSens[3:7]
        )

        middle_tf_PSens = tr.pos_quat_to_hmat(
            middle_fs.tf_PSens[0:3], middle_fs.tf_PSens[3:7]
        )

        middle_tf_SensP = tr.hmat_inv(middle_tf_PSens)

        pose_eular_CthuCmid = np.array([0.0, 0.0, 2.5, 0.0, math.pi, 0.0])
        tf_CthuCmid = tr.poseuler_to_hmat(pose_eular_CthuCmid, "ZYX")

        middle_tf_SensC = (
            middle_tf_SensP @ thumb_tf_PSens @ thumb_tf_SensC @ tf_CthuCmid
        )

        pose_eular_MiddleSensC = tr.hmat_to_poseuler(middle_tf_SensC, "ZYX")

        self.logger.debug(f"pose_eular_ThumbSensC : {pose_eular_ThumbSensC}")
        self.logger.debug(f"pose_eular_MiddleSensC : {pose_eular_MiddleSensC}")

        self.hand.set_contact_info(
            FingerID.THUMB,
            [True, True, True, True, True, True],
            pose_eular_ThumbSensC[0],
            pose_eular_ThumbSensC[1],
            pose_eular_ThumbSensC[2],
            pose_eular_ThumbSensC[5],
            pose_eular_ThumbSensC[4],
            pose_eular_ThumbSensC[3],
        )

        self.hand.set_contact_info(
            FingerID.MIDDLE,
            [True, True, True, True, True, True],
            pose_eular_MiddleSensC[0],
            pose_eular_MiddleSensC[1],
            pose_eular_MiddleSensC[2],
            pose_eular_MiddleSensC[5],
            pose_eular_MiddleSensC[4],
            pose_eular_MiddleSensC[3],
        )

        self.hand.set_wrench_f(FingerID.THUMB, 0.0, 0.0, 3.0)
        self.hand.set_wrench_f(FingerID.MIDDLE, 0.0, 0.0, 3.0)
        self.hand.set_wrench_tau(FingerID.THUMB, 0.0, 0.0, 0.0)
        self.hand.set_wrench_tau(FingerID.MIDDLE, 0.0, 0.0, 0.0)
        self.hand.set_wrench_trigger({FingerID.THUMB: True, FingerID.MIDDLE: True})

        self.logger.debug("force cmd sent")

        # for fid in self.finger_list:
        #     fs = self.hand.get_finger_state(fid)
        #     # TODO: 依據 fs.force_feedback 與 sensor_data 計算最佳力量
        #     # 這裡簡單維持 hold_effort
        #     target_force = self._calc_target_force(fid, fs, sensor_data)
        #     self.hand.set_wrench_f(fid, target_force, 0.0, 0.0)
        #     if self.logger:
        #         self.logger.debug(f"Set force for {fid}: {target_force}")

    # def _calc_target_force(self, fid: FingerID, fs, sensor_data) -> float:
    #     # Placeholder：限制在 hold_effort 內
    #     return min(self.hold_effort, getattr(fs, "force_feedback", 0.0) + 0.5)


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
