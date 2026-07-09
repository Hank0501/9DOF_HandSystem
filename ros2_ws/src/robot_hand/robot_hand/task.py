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
                pos=[math.radians(90)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[math.radians(58.098 +8)],  # 6+5是為了reaching可以預接觸
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[math.radians(-11.9519)],  # -1是為了reaching可以預接觸
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(31.68)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[math.radians(61.87+8)],  # 78.266
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[math.radians(18.8)],  # -4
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
                time=[1.5],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(-30.0)],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(30.0)],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
        },
    },
    "HOME": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
        },
    },
    "CONNECTOR_PREGRASP": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(89.2)],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[math.radians(53.858)],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[math.radians(-13.1)],
                vel=[0.0],
                time=[1.5],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[1.5],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(30.36)],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[math.radians(52.082)],
                vel=[0.0],
                time=[1.5],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[math.radians(17.5)],
                vel=[0.0],
                time=[1.5],
            ),
        },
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

    JOINT_DEVIATION_LIMIT = math.radians(8.0)  # 容許偏差角度, 可依實際測試調整

    def __init__(
        self,
        logger,
        tf_buffer: Buffer,
        command_code: str,
        robot_hand: RobotHand,
        fingers_list: list[FingerID],
        hold_effort: float,
    ):
        super().__init__(robot_hand)
        self.logger = logger
        self.command_code = command_code
        self.fingers_list = fingers_list
        self.hold_effort = hold_effort
        self.force_ctrl_active = False
        self.tf_buffer = tf_buffer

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

        # 根據手指清單提取 poseular_SensC
        poseular_SensC: dict[FingerID, np.ndarray] = {}
        for finger_id in self.fingers_list:
            """"""
            try:
                # 從 frame tree 中提取 tf_SensC
                transform = self.tf_buffer.lookup_transform(
                    SENSOR_FRAME_MAP[finger_id],
                    CONTACT_FRAME_MAP[finger_id],
                    rclpy.time.Time(),
                )
            except Exception as e:
                self.logger.warn(
                    f"lookup_transform tf_SensC failed for {finger_id}: {e}, skipping this cycle"
                )
                return  # 整個這次力控 cycle 跳過，等下次 timer 重試

            # ── 平移 ──
            tx = transform.transform.translation.x  # in m
            ty = transform.transform.translation.y  # in m
            tz = transform.transform.translation.z  # in m
            # ── 旋轉（四元數）──
            qx = transform.transform.rotation.x
            qy = transform.transform.rotation.y
            qz = transform.transform.rotation.z
            qw = transform.transform.rotation.w
            # ── 四元數轉歐拉角 ──
            T = tr.pos_quat_to_hmat(np.array([tx, ty, tz]), np.array([qw, qx, qy, qz]))
            poseular_SensC[finger_id] = tr.hmat_to_poseuler(T, "ZYX")

        # 根據手指清單計算計算最佳力量
        # 尚未做
        wrench_des: dict[FingerID, np.ndarray] = {}
        obj = None
        with self._lock:
            obj = self.command_code
        if obj == "CONNECTOR_A":
            wrench_des[FingerID.THUMB] = np.array(
                [0.0, 0.0, self.hold_effort, 0.0, 0.0, 0.0]
            )
            wrench_des[FingerID.MIDDLE] = np.array(
                [0.0, 0.0, self.hold_effort, 0.0, 0.0, 0.0]
            )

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

        # thumb_fs = self.hand.get_finger_state(FingerID.THUMB)
        # middle_fs = self.hand.get_finger_state(FingerID.MIDDLE)

        # # from sensor
        # # note the order
        # pose_eular_ThumbSensC = np.array(
        #     [
        #         sensor_data.tf_sensc_x,
        #         sensor_data.tf_sensc_y,
        #         sensor_data.tf_sensc_z,
        #         sensor_data.tf_sensc_yaw,
        #         sensor_data.tf_sensc_pitch,
        #         sensor_data.tf_sensc_roll,
        #     ]
        # )

        # thumb_tf_SensC = tr.poseuler_to_hmat(pose_eular_ThumbSensC, "ZYX")

        # thumb_tf_PSens = tr.pos_quat_to_hmat(
        #     thumb_fs.tf_PSens[0:3], thumb_fs.tf_PSens[3:7]
        # )

        # middle_tf_PSens = tr.pos_quat_to_hmat(
        #     middle_fs.tf_PSens[0:3], middle_fs.tf_PSens[3:7]
        # )

        # middle_tf_SensP = tr.hmat_inv(middle_tf_PSens)

        # pose_eular_CthuCmid = np.array([0.0, 0.0, 2.5, 0.0, math.pi, 0.0])
        # tf_CthuCmid = tr.poseuler_to_hmat(pose_eular_CthuCmid, "ZYX")

        # middle_tf_SensC = (
        #     middle_tf_SensP @ thumb_tf_PSens @ thumb_tf_SensC @ tf_CthuCmid
        # )

        # pose_eular_MiddleSensC = tr.hmat_to_poseuler(middle_tf_SensC, "ZYX")

        # # self.logger.debug(f"pose_eular_ThumbSensC : {pose_eular_ThumbSensC}")
        # # self.logger.debug(f"pose_eular_MiddleSensC : {pose_eular_MiddleSensC}")

        # self.hand.set_contact_info(
        #     FingerID.THUMB,
        #     [True, True, True, True, True, True],
        #     pose_eular_ThumbSensC[0],
        #     pose_eular_ThumbSensC[1],
        #     pose_eular_ThumbSensC[2],
        #     pose_eular_ThumbSensC[5],
        #     pose_eular_ThumbSensC[4],
        #     pose_eular_ThumbSensC[3],
        # )

        # self.hand.set_contact_info(
        #     FingerID.MIDDLE,
        #     [True, True, True, True, True, True],
        #     pose_eular_MiddleSensC[0],
        #     pose_eular_MiddleSensC[1],
        #     pose_eular_MiddleSensC[2],
        #     pose_eular_MiddleSensC[5],
        #     pose_eular_MiddleSensC[4],
        #     pose_eular_MiddleSensC[3],
        # )

        # self.hand.set_wrench_f(FingerID.THUMB, 0.0, 0.0, 3.0)
        # self.hand.set_wrench_f(FingerID.MIDDLE, 0.0, 0.0, 3.0)
        # self.hand.set_wrench_tau(FingerID.THUMB, 0.0, 0.0, 0.0)
        # self.hand.set_wrench_tau(FingerID.MIDDLE, 0.0, 0.0, 0.0)
        # self.hand.set_wrench_trigger({FingerID.THUMB: True, FingerID.MIDDLE: True})

        # self.logger.debug("force cmd sent")

        # for fid in self.fingers_list:
        #     fs = self.hand.get_finger_state(fid)
        #     # TODO: 依據 fs.force_feedback 與 sensor_data 計算最佳力量
        #     # 這裡簡單維持 hold_effort
        #     target_force = self._calc_target_force(fid, fs, sensor_data)
        #     self.hand.set_wrench_f(fid, target_force, 0.0, 0.0)
        #     if self.logger:
        #         self.logger.debug(f"Set force for {fid}: {target_force}")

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
                self.hand.set_wrench_f(fid, 0, 0, 0)
                self.hand.set_wrench_tau(fid, 0, 0, 0)
            self.hand.set_wrench_trigger({fid: True for fid in self.fingers_list})
            time.sleep(1.0)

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
