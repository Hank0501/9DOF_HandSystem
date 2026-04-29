import threading
from enum import IntEnum
from dataclasses import dataclass, field
from typing import Optional

# Action / Message imports (假設已定義好)
from typing import List
import os
import can


# ─────────────────────────────────────────────
#  CAN 通訊常數
# ─────────────────────────────────────────────
class FingerMode(IntEnum):
    IDLE = 0
    POS = 1
    FORCE = 2


class FingerID(IntEnum):
    THUMB = 0
    INDEX = 1
    MIDDLE = 2


class JointID(IntEnum):
    # Label from the proximal joint to the distal one.
    JOINT1 = 0
    JOINT2 = 1
    JOINT3 = 2


class CANID(IntEnum):
    # CAN Frame ID 定義
    CAN_ID_SET_MODE = 0x100
    CAN_ID_SET_POS_CMD = 0x200
    CAN_ID_SET_FORCE_CMD = 0x300

    CAN_ID_STATUS_BASE = 0x400  # 0x400 + finger_id


# ─────────────────────────────────────────────
#  關節狀態 dataclass
# ─────────────────────────────────────────────
@dataclass
class JointState:
    angle: List[float] = field(default_factory=list)

    # 0 ~ 1 means free to stalled
    stalled_level: List[float] = field(default_factory=list)


# ─────────────────────────────────────────────
#  手指狀態 dataclass
# ─────────────────────────────────────────────
@dataclass
class FingerState:
    mode: FingerMode = FingerMode.IDLE
    joint: JointState = field(
        default_factory=lambda: JointState(angle=[], stalled_level=[])
    )
    traj_progress: float = 0.0  # 0.0 ~ 1.0
    traj_done: bool = False


# ─────────────────────────────────────────────
#  RobotHand：狀態儲存 + CAN通訊
# ─────────────────────────────────────────────
class RobotHand:
    """
    持有所有手指狀態，提供CAN讀寫介面。
    所有公開屬性的讀寫都受 _lock 保護。
    """

    def __init__(self, logger):

        self.logger = logger

        # 保護 RobotHand 物件內部屬性的一致性
        self._lock = threading.Lock()

        FINGER_JOINT_COUNT = {FingerID.THUMB: 3, FingerID.INDEX: 3, FingerID.MIDDLE: 3}

        # fingers dictionary
        self.fingers = {}
        for fid, count in FINGER_JOINT_COUNT.items():
            self.fingers[fid] = FingerState(
                joint=JointState(angle=[0.0] * count, stalled_level=[0.0] * count)
            )

        # CAN socket（linux socketcan）
        os.system("sudo ip link set can0 down")
        os.system("sudo ip link set can0 type can bitrate 1000000")
        os.system("sudo ifconfig can0 up")
        self.ch = can.interface.Bus(channel="can0", interface="socketcan")

        # self._sock = socket.socket(socket.PF_CAN, socket.SOCK_RAW, socket.CAN_RAW)
        # self._sock.bind((can_channel,))
        # self._sock.settimeout(1.0)

    # ── CAN 原始讀寫 ──────────────────────────

    def can_read_frame(self) -> Optional[tuple[int, bytearray]]:
        """"""
        try:
            # This line is a blocking method
            canMsg = self.ch.recv(timeout=1.0)
            if canMsg is None:
                # self.logger.warning("CAN read timeout")
                return None
            self.logger.info(canMsg)
            return canMsg.arbitration_id, canMsg.data
        except Exception as e:
            self.logger.error(f"CAN read error: {e}")

            return None

    def can_send_frame(self, can_id: int, data: list):
        try:
            msg = can.Message(
                arbitration_id=can_id,
                data=data,
                is_extended_id=False,
            )
            self.ch.send(msg)
            return True
        except can.CanError as e:
            self.logger.error(f"CAN send error: {e}")
            return False

    # ── 狀態更新（由CAN read thread呼叫）──────

    def update_from_can(self, can_id: int, data: bytearray):
        """解析STM回傳的CAN封包，更新對應手指狀態"""
        if not (CANID.CAN_ID_STATUS_BASE <= can_id):
            return

        # with self._lock:
        #     fs = self.fingers[finger_id]
        #     fs.mode = FingerMode(mode_val)
        #     fs.joint_angle = angle_raw / 100.0
        #     fs.traj_progress = traj_raw / 100.0
        #     fs.force_feedback = force_raw / 10.0
        #     fs.traj_done = bool(done)

    def get_finger_state(self, finger_id: FingerID) -> FingerState:
        """Thread-safe 取得手指狀態的副本"""
        with self._lock:
            fs = self.fingers[finger_id]
            # 純資料, 直接回傳副本即可
            return FingerState(
                mode=fs.mode,
                joint=fs.joint,
                traj_progress=fs.traj_progress,
                force_feedback=fs.force_feedback,
                traj_done=fs.traj_done,
            )

    def get_max_stall(self, finger_id: FingerID) -> float:
        """"""

    def is_all_traj_done(self, finger_ids: list[FingerID]) -> bool:
        """"""
        with self._lock:
            return all(self.fingers[fid].traj_done for fid in finger_ids)

    # ── 控制命令 ──────────────────────────────

    def set_finger_mode(self, finger_id: FingerID, mode: FingerMode):
        """"""
        # data = struct.pack("<BB", finger_id.value, mode.value)
        # self.can_send_frame(CANID.CAN_ID_SET_MODE | finger_id.value, data)
        self.logger.debug("Setting finger mode")

    def set_mode_trigger(self, trig_dict: dict[FingerID, bool]):
        """"""
        self.logger.debug("Setting mode trigger")

    def set_pos_command(
        self,
        finger_id: FingerID,
        joint_id: JointID,
        time: float,
        position: float,
        velocity: float = 0.0,
    ):
        """target_angle in rad"""
        # data = struct.pack("<Bh", finger_id.value, int(target_angle * 100))
        # self.can_send_frame(CANID.CAN_ID_SET_POS_CMD | finger_id.value, data)
        self.logger.debug("Setting position command")

    def set_pos_cmd_enable(self, enable_dict: dict[FingerID, bool]):
        """"""

    def set_contact_info(
        self,
        finger_id: FingerID,
        wrench_basis: list,
        x: float,
        y: float,
        z: float,
        roll: float,
        pitch: float,
        yaw: float,
    ):
        """"""
        self.logger.debug("Setting contact_info")

    def set_wrench_f(self, finger_id: FingerID, f_x: float, f_y: float, f_z: float):
        """force in N"""
        # data = struct.pack("<BH", finger_id.value, int(force * 10))
        # self.can_send_frame(CANID.CAN_ID_SET_FORCE_CMD | finger_id.value, data)
        self.logger.debug("Setting wrench F")

    def set_wrench_tau(
        self, finger_id: FingerID, tau_x: float, tau_y: float, tau_z: float
    ):
        """"""
        self.logger.debug("Setting wrench Tau")

    def set_wrench_trigger(self, trig_dict: dict[FingerID, bool]):
        """"""
        self.logger.debug("Setting wrench trigger")

    def set_grav_in_palm(self, grav_vec: list[float]):
        """"""
        self.logger.debug("Setting gravity vector in palm")

    # def set_all_fingers_mode(self, mode: FingerMode):
    #     """"""
    #     # for fid in FingerID:
    #     #     self.set_finger_mode(fid, mode)

    def shutdown(self):
        self.ch.shutdown()
        os.system("sudo ifconfig can0 down")
        print("RobotHand CAN interface shutdown complete.")
