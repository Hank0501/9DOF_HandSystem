import threading
import time
import math
from enum import Enum, auto
from dataclasses import dataclass
import numpy as np
from dm_robotics.transformations import transformations as tr
from typing import Optional
from robot_hand.hand_driver import RobotHand, FingerID, JointID, FingerMode
from robot_hand.constant import SENSOR_FRAME_MAP, CONTACT_FRAME_MAP
from robot_hand_interfaces.msg import SensorInfo
from tf2_ros import TransformBroadcaster, StaticTransformBroadcaster
from tf2_ros.buffer import Buffer
import rclpy
from robot_hand.grasp_force_solver import GraspForceSolver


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


@dataclass
class JointTrajectory:
    pos: list[float]  # rad
    vel: list[float]  # rad/s
    time: list[float]  # seconds


# ─────────────────────────────────────────────
#  MotionTask
# ─────────────────────────────────────────────
class MotionTask(BaseTask):
    """手指位控相關的 task"""

    def __init__(
        self,
        logger,
        robot_hand: RobotHand,
    ):
        super().__init__(robot_hand)
        self.logger = logger
        self.motion: Optional[dict[FingerID, dict[JointID, JointTrajectory]]] = None
        self.fingers_list: Optional[list[FingerID]] = None

    def check_and_set_pos_mode(self):
        """檢查各手指模式並切換至位控"""
        for finger_id in self.fingers_list:
            finger = self.hand.get_finger_state(finger_id)
            if finger.mode != FingerMode.POS:
                self.hand.set_finger_mode(finger_id, FingerMode.POS)
                time.sleep(0.01)
                # self.hand.set_mode_trigger({finger_id: True})
                # time.sleep(0.01)
        self.hand.set_mode_trigger({fid: True for fid in self.fingers_list})
        time.sleep(0.01)
        self.logger.debug(
            f"Finger {self.fingers_list} modes set to POS, starting trajectory"
        )

    def send_motion_traj(self) -> bool:
        """根據 command_code 將軌跡寫入機器手"""
        if self.motion is None:
            self.logger.debug("Motion command not found")
            return False
        for finger_id, finger_traj in self.motion.items():
            for joint_id, joint_traj in finger_traj.items():
                for i in range(len(joint_traj.time)):
                    self.hand.set_pos_command(
                        finger_id=finger_id,
                        joint_id=joint_id,
                        time=joint_traj.time[i],
                        position=joint_traj.pos[i],
                        velocity=joint_traj.vel[i],
                    )
                    time.sleep(0.01)  # 等待 10ms
        self.logger.debug("All trajectory command sent")
        return True

    def start_motion(self):
        """同步觸發手指開始軌跡追蹤"""
        self.hand.set_pos_cmd_enable(
            {finger_id: True for finger_id in self.fingers_list}
        )
        self.logger.debug("Trajectory command enabled")

    def stop_motion(self, state: TaskState):
        """停止機器手的軌跡追蹤, 注意機器手停止後會自動清除軌跡佇列命令"""
        self.hand.set_pos_cmd_enable(
            {finger_id: False for finger_id in self.fingers_list}
        )
        self.set_state(state)
        self.logger.debug("Trajectory command disabled")

    def check_pos_done(self) -> bool:
        """回傳是否所有目標手指軌跡完成"""
        return self.hand.is_all_traj_done(self.fingers_list)


# ─────────────────────────────────────────────
#  ReachingTask
# ─────────────────────────────────────────────
# 夾取動作對應的目標角度表（依實際填入）
# 巢狀字典
REACHING_MOTION_TABLE: dict[str, dict[FingerID, dict[JointID, JointTrajectory]]] = {
    "CONNECTOR_A": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(91.0)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(58.098-2 +8)],  # 6+5是為了reaching可以預接觸
                pos=[1.027 + math.radians(3), 1.027 + math.radians(8)],
                vel=[0.0, 0.0],
                time=[2.0, 2.5],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(-11.9519-1.0)],  # -1是為了reaching可以預接觸
                pos=[-0.225, -0.225],
                vel=[0.0, 0.0],
                time=[2.0, 3.0],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(30)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[1.098, 1.098],
                vel=[0.0, 0.0],
                time=[2.0, 3.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.293, 0.293],
                vel=[0.0, 0.0],
                time=[2.0, 3.0],
            ),
        },
    },
    "FAN": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.85378],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(58.098-2 +8)],  # 6+5是為了reaching可以預接觸
                pos=[1.10667, 1.10667+math.radians(1)],
                vel=[0.0, 0.0],
                time=[2.0, 3.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(-11.9519-1.0)],  # -1是為了reaching可以預接觸
                pos=[-0.1733],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[-0.16567],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[0.63507+math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.82835-math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                # pos=[0.07976, 0.07976-math.radians(5)],
                pos=[0.16414-math.radians(2), 0.16414-math.radians(3)],
                vel=[0.0, 0.0],
                time=[2.0, 3.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[0.50161, 0.50161+math.radians(1)],
                vel=[0.0, 0.0],
                time=[2.0, 3.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.86823],
                vel=[0.0],
                time=[2.0],
            ),
        },
    }
}


class ReachingTask(MotionTask):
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
        super().__init__(logger, robot_hand)
        self.logger = logger
        self.command_code = command_code
        self.motion = REACHING_MOTION_TABLE.get(command_code)
        self.fingers_list = list(REACHING_MOTION_TABLE.get(command_code, {}).keys())
        self.logger.debug("ReachingTask initialized")


# ─────────────────────────────────────────────
#  GestureTask
# ─────────────────────────────────────────────

GESTURE_MOTION_TABLE: dict[str, dict[FingerID, dict[JointID, JointTrajectory]]] = {
    "FULLY_OPEN": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(-30.0)],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(30.0)],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
        },
    },
    "HOME": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
        },
    },
    "CONNECTOR_PREGRASP": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(91.0)],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(53.858-2)],
                pos=[1.025 - math.radians(10)],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(-13.1)],
                pos=[-0.233],
                vel=[0.0],
                time=[0.8],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(30.36)],  # math.radians(30.36)
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(52.082)], # math.radians(52.082)
                pos=[1.112 - math.radians(10)],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(17.5)], # math.radians(17.5)
                pos=[0.3],
                vel=[0.0],
                time=[0.8],
            ),
        },
    },
    # 適用於風扇靜止時抓取
    "FAN_PREGRASP_ALL": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.85378 - math.radians(4)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(58.098-2 +8)],  # 6+5是為了reaching可以預接觸
                pos=[1.10667],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(-11.9519-1.0)],  # -1是為了reaching可以預接觸
                pos=[-0.1733],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[-0.16567],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[0.63507+math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.82835-math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                # pos=[0.07976, 0.07976-math.radians(5)],
                pos=[0.16414],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[0.50161-math.radians(2.2)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.86823+math.radians(2.2)],
                vel=[0.0],
                time=[2.0],
            ),
        },
    },
    # 僅Ind 和 Mid 優先至定位
    "FAN_PREGRASP_I_M": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(30)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(58.098-2 +8)],  # 6+5是為了reaching可以預接觸
                pos=[0.0],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(-11.9519-1.0)],  # -1是為了reaching可以預接觸
                pos=[math.radians(45)],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[-0.16567],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[0.63507+math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.82835-math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                # pos=[0.07976, 0.07976-math.radians(5)],
                pos=[0.16414-math.radians(2)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[0.50161],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.86823],
                vel=[0.0],
                time=[2.0],
            ),
        },
    },
    # 僅Ind 和 Thu 優先至定位
    "FAN_PREGRASP_T_I": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.85378],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(58.098-2 +8)],  # 6+5是為了reaching可以預接觸
                pos=[1.10667],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(-11.9519-1.0)],  # -1是為了reaching可以預接觸
                pos=[-0.1733],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[-0.16567],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[0.63507+math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.82835-math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                # pos=[0.07976, 0.07976-math.radians(5)],
                pos=[math.radians(15)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[math.radians(10)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[math.radians(80)],
                vel=[0.0],
                time=[2.0],
            ),
        },
    },
    "THUMB_CMC_0": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(0)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
    "THUMB_CMC_30": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(30)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
    "THUMB_CMC_60": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(60)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
    "THUMB_CMC_90": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(90)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
    "THUMB_MCP_0": {
        FingerID.THUMB: {
            JointID.JOINT2: JointTrajectory(
                pos=[math.radians(0)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
    "THUMB_MCP_25": {
        FingerID.THUMB: {
            JointID.JOINT2: JointTrajectory(
                pos=[math.radians(25)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
    "THUMB_MCP_50": {
        FingerID.THUMB: {
            JointID.JOINT2: JointTrajectory(
                pos=[math.radians(50)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
    "THUMB_MCP_75": {
        FingerID.THUMB: {
            JointID.JOINT2: JointTrajectory(
                pos=[math.radians(75)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
}


class GestureTask(MotionTask):

    def __init__(
        self, logger, robot_hand: RobotHand, target_pose_name: str = None, motion=None
    ):
        super().__init__(logger, robot_hand)
        self.logger = logger

        if motion is None and target_pose_name not in GESTURE_MOTION_TABLE:
            self.logger.warn(
                "motion is None and target_pose_name not in GESTURE_MOTION_TABLE when GestureTask initializing"
            )

        if motion is None:
            motion = GESTURE_MOTION_TABLE.get(target_pose_name)

        self.target_pose_name = target_pose_name
        self.motion = motion
        self.fingers_list = list(motion.keys()) if motion is not None else []
        self.logger.debug("GestureTask initialized")


# ─────────────────────────────────────────────
#  GraspingTask
# ─────────────────────────────────────────────


class GraspingTask(BaseTask):

    JOINT_DEVIATION_LIMIT = math.radians(20.0)  # 容許偏差角度, 可依實際測試調整

    def __init__(
        self,
        logger,
        tf_buffer: Buffer,
        command_code: str,
        robot_hand: RobotHand,
        fingers_list: list[FingerID],
        hold_effort: float,
        contacts: list[dict],
    ):
        super().__init__(robot_hand)
        self.logger = logger
        self.command_code = command_code
        self.fingers_list = fingers_list
        self.hold_effort = hold_effort # in N
        self.force_ctrl_active = False
        self.tf_buffer = tf_buffer
        self.gf_solver = GraspForceSolver(
            contacts, n_edge=8, f_min=hold_effort, verbose=False
        )

        # ── 關節角度安全網 ──
        # 記錄 grasping task 建立當下(即 reaching 結束時)的各關節角度,
        # 作為之後 force control 過程中判斷是否「跑飛」的基準
        self.reference_angles: dict[FingerID, dict[JointID, float]] = {}
        self._snapshot_reference_angles()

        self.logger.debug("GraspingTask initialized")

    def _snapshot_reference_angles(self):
        """記錄目前各關節角度作為後續偏差判斷基準"""
        for fid in self.fingers_list:
            finger = self.hand.get_finger_state(fid)
            self.reference_angles[fid] = {
                jid: joint_state.angle for jid, joint_state in finger.joint.items()
            }
        self.logger.debug(
            f"Grasping reference angles snapshot: {self.reference_angles}"
        )

    def check_joint_deviation(self) -> bool:
        """
        檢查目前關節角度是否偏離 reaching 結束時的角度過多。
        回傳 True 代表正常,False 代表已超出安全範圍。
        """
        for fid in self.fingers_list:
            finger = self.hand.get_finger_state(fid)
            ref = self.reference_angles.get(fid, {})
            for jid, joint_state in finger.joint.items():
                ref_angle = ref.get(jid)
                if ref_angle is None:
                    continue
                deviation = abs(joint_state.angle - ref_angle)
                if deviation > self.JOINT_DEVIATION_LIMIT:
                    self.logger.warn(
                        f"Joint deviation exceeded: finger={fid}, joint={jid}, "
                        f"deviation={math.degrees(deviation):.2f} deg "
                        f"(limit={math.degrees(self.JOINT_DEVIATION_LIMIT):.2f} deg)"
                    )
                    return False
        return True

    def set_force_ctrl_active(self, value: bool):
        with self._lock:
            self.force_ctrl_active = value

    def get_force_ctrl_active(self) -> bool:
        with self._lock:
            return self.force_ctrl_active

    def compute_and_send_force(self, sensor_data: SensorInfo = None):
        """
        由 force timer 定期呼叫。
        即使 GraspObj action 已返回，只要 force_ctrl_active=True 就繼續執行。
        """
        with self._lock:
            if not self.force_ctrl_active:
                return
        if sensor_data is None:
            return

        # 根據手指清單提取 poseular_SensC 和 posquat_SensC
        poseular_SensC: dict[FingerID, np.ndarray] = {}
        posquat_ObjC: list[list] = []
        for finger_id in self.fingers_list:
            """"""
            tf_SensC = self.tf_buffer.lookup_transform(
                SENSOR_FRAME_MAP[finger_id],
                CONTACT_FRAME_MAP[finger_id],
                rclpy.time.Time(),
                timeout=rclpy.duration.Duration(seconds=0.1) # 願意等待的時間
            )
            tf_ObjC = self.tf_buffer.lookup_transform(
                "grasped_object",
                CONTACT_FRAME_MAP[finger_id],
                rclpy.time.Time(),
                timeout=rclpy.duration.Duration(seconds=0.1) # 願意等待的時間
            )
            # try:
            #     # 從 frame tree 中提取 tf_SensC
            #     tf_SensC = self.tf_buffer.lookup_transform(
            #         SENSOR_FRAME_MAP[finger_id],
            #         CONTACT_FRAME_MAP[finger_id],
            #         rclpy.time.Time(),
            #     )
            #     tf_ObjC = self.tf_buffer.lookup_transform(
            #         "grasped_object",
            #         CONTACT_FRAME_MAP[finger_id],
            #         rclpy.time.Time(),
            #     )
            # except Exception as e:
            #     self.logger.warn(
            #         f"lookup_transform tf_SensC failed for {finger_id}: {e}, skipping this cycle"
            #     )
            #     return  # 整個這次力控 cycle 跳過，等下次 timer 重試

            # ── 平移 ──
            tx = tf_SensC.transform.translation.x  # in m
            ty = tf_SensC.transform.translation.y  # in m
            tz = tf_SensC.transform.translation.z  # in m
            # ── 旋轉（四元數）──
            qx = tf_SensC.transform.rotation.x
            qy = tf_SensC.transform.rotation.y
            qz = tf_SensC.transform.rotation.z
            qw = tf_SensC.transform.rotation.w
            # ── 四元數轉歐拉角 ──
            T = tr.pos_quat_to_hmat(np.array([tx, ty, tz]), np.array([qw, qx, qy, qz]))
            poseular_SensC[finger_id] = tr.hmat_to_poseuler(T, "ZYX")

            # ── 平移 ──
            tx = tf_ObjC.transform.translation.x * 1000.0  # convert to mm
            ty = tf_ObjC.transform.translation.y * 1000.0  # convert to mm
            tz = tf_ObjC.transform.translation.z * 1000.0  # convert to mm
            # ── 旋轉（四元數）──
            qx = tf_ObjC.transform.rotation.x
            qy = tf_ObjC.transform.rotation.y
            qz = tf_ObjC.transform.rotation.z
            qw = tf_ObjC.transform.rotation.w
            posquat_ObjC.append([tx, ty, tz, qx, qy, qz, qw])

        # 根據手指清單計算計算最佳力量
        w_obj_des = np.zeros(6)

        qp_res = self.gf_solver.solve(w_obj_des, pose_list=posquat_ObjC)
        if not qp_res.success:
            raise RuntimeError(f"Contact force QP failed: {qp_res.status}")

        wrench_des: dict[FingerID, np.ndarray] = {}
        for finger_id, B, h_i in zip(
            self.fingers_list, self.gf_solver.B_list, qp_res.h_des_list
        ):
            wrench_des[finger_id] = B @ h_i  # (6,) [fx fy fz taux tauy tauz]
            # self.logger.debug(f"Finger {finger_id} wrench_des: {wrench_des[finger_id]}")
            # self.logger.debug(f"QP problem solving time: {qp_res.solve_time}")

        # wrench_des: dict[FingerID, np.ndarray] = {}
        # obj = None
        # with self._lock:
        #     obj = self.command_code
        # if obj == "CONNECTOR_A":
        #     wrench_des[FingerID.THUMB] = np.array(
        #         [0.0, 0.0, self.hold_effort, 0.0, 0.0, 0.0]
        #     )
        #     wrench_des[FingerID.MIDDLE] = np.array(
        #         [0.0, 0.0, self.hold_effort, 0.0, 0.0, 0.0]
        #     )

        WRENCH_BASIS_MAP: dict[FingerID, list[bool]] = {
            FingerID.THUMB: sensor_data.thumb_wrench_basis,
            FingerID.INDEX: sensor_data.index_wrench_basis,
            FingerID.MIDDLE: sensor_data.middle_wrench_basis,
        }
        for finger_id in self.fingers_list:
            self.hand.set_contact_info(
                finger_id,
                WRENCH_BASIS_MAP[finger_id],
                poseular_SensC[finger_id][0],  # x
                poseular_SensC[finger_id][1],  # y
                poseular_SensC[finger_id][2],  # z
                poseular_SensC[finger_id][5],  # yaw
                poseular_SensC[finger_id][4],  # pitch
                poseular_SensC[finger_id][3],  # roll
            )
            self.hand.set_wrench_f(
                finger_id,
                wrench_des[finger_id][0],  # fx
                wrench_des[finger_id][1],  # fy
                wrench_des[finger_id][2],  # fz
            )
            self.hand.set_wrench_tau(
                finger_id,
                wrench_des[finger_id][3],  # taux
                wrench_des[finger_id][4],  # tauy
                wrench_des[finger_id][5],  # tauz
            )

        self.hand.set_wrench_trigger({fid: True for fid in self.fingers_list})

    def check_and_set_force_mode(self):
        for finger_id in self.fingers_list:
            finger = self.hand.get_finger_state(finger_id)
            if finger.mode != FingerMode.FORCE:
                self.hand.set_finger_mode(finger_id, FingerMode.FORCE)
                time.sleep(0.01)
        self.hand.set_mode_trigger({fid: True for fid in self.fingers_list})
        time.sleep(0.01)
        self.logger.debug("Finger modes set to FORCE, starting force control")

    def stop_grasping(self, state: TaskState):
        if self.is_terminal():
            return
        else:
            self.set_force_ctrl_active(False)  # 關閉力量命令輸出
            time.sleep(0.01)

            # 0 力量命令
            for fid in self.fingers_list:
                self.hand.set_wrench_f(fid, 0, 0, 1.0)
                self.hand.set_wrench_tau(fid, 0, 0, 0)
            self.hand.set_wrench_trigger({fid: True for fid in self.fingers_list})
            # time.sleep(1.02)# 接頭
            time.sleep(0.5)

            # 切換手指為位控
            for finger_id in self.fingers_list:
                self.hand.set_finger_mode(finger_id, FingerMode.POS)
                time.sleep(0.01)

            self.hand.set_mode_trigger({fid: True for fid in self.fingers_list})
            time.sleep(0.01)

            self.hand.set_tf_PSens_resp_freq(
                {fid: False for fid in self.fingers_list}, 0.0
            )
            time.sleep(0.01)
            self.set_state(state)
        self.logger.debug("Stop grasping")

    # def _calc_target_force(self, fid: FingerID, fs, sensor_data) -> float:
    #     # Placeholder：限制在 hold_effort 內
    #     return min(self.hold_effort, getattr(fs, "force_feedback", 0.0) + 0.5)
