from sys import flags
import threading
from enum import IntEnum
from dataclasses import dataclass, field
from typing import Optional
import math
import numpy as np
from dm_robotics.transformations import transformations as tr
import os
import can
import copy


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
    CANID_PING = 0
    CANID_FINGER_MODE = 1
    CANID_FINGER_MODE_TRIG = 2
    CANID_JOINT_POS_CMD = 3
    CANID_JOINT_POS_CMD_ENABLE = 4
    CANID_FINGER_CONT_INFO_TRAN = 5
    CANID_FINGER_CONT_INFO_ROT = 6
    CANID_FINGER_FORCE_CMD = 7
    CANID_FINGER_TORQUE_CMD = 8
    CANID_FINGER_WRENCH_CMD_TRIG = 9
    CANID_GRAV_IN_PALM = 10
    CANID_SETTING_STALLED_PARAM = 11
    CANID_SETTING_RESP_FINGER_STATE = 12
    CANID_SETTING_RESP_JOINT_STATE = 13
    CANID_SETTING_RESP_TFPSENS = 14
    CANID_CLEAR_WARNING = 15

    CANID_RESP_BASE = 100

    CANID_PING_RESP = 101
    CANID_FINGER_STATE_RESP = 102
    CANID_JOINT_STATE_RESP = 103
    CANID_TF_PSENS_TRAN_RESP = 104
    CANID_TF_PSENS_ROT_RESP = 105


class CANDataResolution:
    CAN_FORCE_RESOLUTION = 0.01
    CAN_TORQUE_RESOLUTION = 0.01
    CAN_TIME_RESOLUTION = 0.05
    CAN_POS_RESOLUTION = 0.001534
    CAN_VEL_RESOLUTION = 0.024
    CAN_TAUM_RESOLUTION = 4.0
    CAN_TF_TRANS_RESOLUTION = 0.05
    CAN_TF_ROT_RESOLUTION = 0.001
    CAN_GRAV_RESOLUTION = 0.001
    CAN_UNIT_BYTE_RESOLUTION = 1 / 255.0
    CAN_RESP_FREQ_RESOLUTION = 1.0


# ─────────────────────────────────────────────
#  關節狀態 dataclass
# ─────────────────────────────────────────────
@dataclass
class JointState:
    # angle: List[float] = field(default_factory=list)

    # # 0 ~ 1 means free to stalled
    # stalled_level: List[float] = field(default_factory=list)
    # traj_progress: float = 0.0

    angle: float = 0.0  # in rad
    stalled_level: float = 0.0
    traj_progress: float = 0.0


# ─────────────────────────────────────────────
#  手指狀態 dataclass
# ─────────────────────────────────────────────
@dataclass
class FingerState:
    mode: FingerMode = FingerMode.IDLE
    # joint: JointState = field(
    #     default_factory=lambda: JointState(angle=[], stalled_level=[])
    # )

    joint: dict[JointID, JointState] = field(default_factory=dict)

    traj_done: bool = False
    max_stalled_level: float = 0.0
    error_code: int = 0

    tf_PSens: np.ndarray = field(
        default_factory=lambda: np.array([0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0])
    )  # [x, y, z, qw, qx, qy, qz], in m and dimensionless
    resp_switch: dict[CANID, bool] = field(
        default_factory=lambda: {
            CANID.CANID_FINGER_STATE_RESP: True,
            CANID.CANID_JOINT_STATE_RESP: False,
            CANID.CANID_TF_PSENS_TRAN_RESP: False,
        }
    )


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
        # self.fingers: dict[FingerID, FingerState] = {
        #     fid: FingerState(
        #         joint=JointState(angle=[0.0] * count, stalled_level=[0.0] * count)
        #     )
        #     for fid, count in FINGER_JOINT_COUNT.items()
        # }

        self.fingers: dict[FingerID, FingerState] = {
            fid: FingerState(joint={JointID(i): JointState() for i in range(count)})
            for fid, count in FINGER_JOINT_COUNT.items()
        }

        self.is_hand_online = False

        # CAN socket（linux socketcan）
        # 可用 canbusload can0@100000 -r -t -b -c 查看can使用情形
        os.system("sudo ip link set can0 down")
        os.system("sudo ip link set can0 type can bitrate 100000 sample-point 0.75")
        os.system("sudo ip link set can0 up")
        os.system("sudo ip link set can0 txqueuelen 1000")
        self.ch = can.interface.Bus(channel="can0", interface="socketcan")

        self._send_lock = threading.Lock()  # 專門保護CAN發送

         # ── Ping 機制 ──────────────────────────
        self._ping_event = threading.Event()
        self._ping_lock = threading.Lock()  # 避免多執行緒同時呼叫 ping() 互相干擾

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
            # self.logger.info(str(canMsg))
            return canMsg.arbitration_id, canMsg.data
        except Exception as e:
            self.logger.error(f"CAN read error: {e}")

            return None

    def can_send_frame(self, can_id: int, data: list)->bool:
        with self._send_lock:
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

    def update_from_can(self, can_id: int, data: bytearray) -> bool:
        """解析STM回傳的CAN封包，更新對應手指狀態"""
        if can_id <= CANID.CANID_RESP_BASE:
            return False
        
        if can_id == CANID.CANID_PING_RESP:
            # ping 只代表 CAN link 通了，不代表已完成初始化，
            # 是否 set_hand_online 交給呼叫端(HandControl)決定
            self._ping_event.set()
            return True

        if can_id == CANID.CANID_FINGER_STATE_RESP:
            self._update_finger_state(data)
        elif can_id == CANID.CANID_JOINT_STATE_RESP:
            self._update_joint_state(data)
        elif can_id == CANID.CANID_TF_PSENS_TRAN_RESP:
            self._update_tf_PSens_tran(data)
        elif can_id == CANID.CANID_TF_PSENS_ROT_RESP:
            self._update_tf_PSens_rot(data)

        # 有收到這幾個state resp才算初始化成功的online, 所以運行中機器手按了reset後也會被視作斷線而觸發ping
        self.set_hand_online(True)
        return True

    def _update_finger_state(self, data: bytearray):
        """解析CAN封包,更新對應手指狀態"""
        # 這裡的解析邏輯需要和STM端的封包格式一致
        if len(data) < 8:
            self.logger.warning("Invalid finger state response length")
            return

        try:
            finger_id = FingerID(data[0])
        except ValueError:
            self.logger.warning(f"Unknown finger_id: {data[0]}")
            return

        mode = data[1]
        traj_done = bool(data[2])
        max_stalled_level = (
            data[3] * CANDataResolution.CAN_UNIT_BYTE_RESOLUTION
        )  # 以0-255表示0.0-1.0
        error = (data[5] << 8) | data[4]

        with self._lock:
            if finger_id in self.fingers:
                fs = self.fingers[finger_id]
                fs.mode = FingerMode(mode)
                fs.traj_done = traj_done
                fs.max_stalled_level = max_stalled_level
                fs.error_code = error
                fs.resp_switch[CANID.CANID_FINGER_STATE_RESP] = True  # 收到就立起來
                # self.logger.debug(
                #     f"Received finger '{finger_id}' state : traj_done='{traj_done}', error_code='{error}'"
                # )
            else:
                self.logger.warning(
                    f"Received state for unknown finger ID: {finger_id}"
                )

    def _update_joint_state(self, data: bytearray):
        """解析CAN封包,更新對應手指關節狀態"""
        if len(data) < 8:
            self.logger.warning("Invalid joint state response length")
            return

        try:
            finger_id = FingerID(data[0])
        except ValueError:
            self.logger.warning(f"Unknown finger_id: {data[0]}")
            return
        try:
            joint_id = JointID(data[1])
        except ValueError:
            self.logger.warning(f"Unknown joint_id: {data[1]}")
            return
        traj_progress = data[2] * CANDataResolution.CAN_UNIT_BYTE_RESOLUTION
        angle = self._two_bytes_to_float(
            data[3], data[4], CANDataResolution.CAN_POS_RESOLUTION
        )
        stalled_level = data[5] * CANDataResolution.CAN_UNIT_BYTE_RESOLUTION

        with self._lock:
            if finger_id in self.fingers:
                fs = self.fingers[finger_id]
                joint = fs.joint[joint_id]
                joint.angle = angle
                joint.stalled_level = stalled_level
                joint.traj_progress = traj_progress
                fs.resp_switch[CANID.CANID_JOINT_STATE_RESP] = True  # 收到就立起來
            else:
                self.logger.warning(
                    f"Received joint state for unknown finger ID: {finger_id}"
                )

    def _update_tf_PSens_tran(self, data: bytearray):
        """解析CAN封包,更新tf_PSens"""
        if len(data) < 8:
            self.logger.warning("Invalid TF PSens response length")
            return
        try:
            finger_id = FingerID(data[0])
        except ValueError:
            self.logger.warning(f"Unknown finger_id: {data[0]}")
            return

        tf_x = self._two_bytes_to_float(
            data[1], data[2], CANDataResolution.CAN_TF_TRANS_RESOLUTION
        )
        tf_y = self._two_bytes_to_float(
            data[3], data[4], CANDataResolution.CAN_TF_TRANS_RESOLUTION
        )
        tf_z = self._two_bytes_to_float(
            data[5], data[6], CANDataResolution.CAN_TF_TRANS_RESOLUTION
        )

        # tf_x = self._one_byte_to_float(
        #     data[1], CANDataResolution.CAN_TF_TRANS_RESOLUTION, True
        # )
        # tf_y = self._one_byte_to_float(
        #     data[2], CANDataResolution.CAN_TF_TRANS_RESOLUTION, True
        # )
        # tf_z = self._one_byte_to_float(
        #     data[3], CANDataResolution.CAN_TF_TRANS_RESOLUTION, True
        # )

        # tf_roll = self._one_byte_to_float(
        #     data[4], CANDataResolution.CAN_TF_ROT_RESOLUTION, True
        # )

        # tf_pitch = self._one_byte_to_float(
        #     data[5], CANDataResolution.CAN_TF_ROT_RESOLUTION, True
        # )

        # tf_yaw = self._one_byte_to_float(
        #     data[6], CANDataResolution.CAN_TF_ROT_RESOLUTION, True
        # )

        # poseular = np.array([tf_x, tf_y, tf_z, tf_yaw, tf_pitch, tf_roll])
        # # self.logger.debug(f"tf_PSens of finger {finger_id} :  {pose_eular}")
        # T = tr.poseuler_to_hmat(poseular, "ZYX")

        with self._lock:
            if finger_id in self.fingers:
                fs = self.fingers[finger_id]
                # pos, quat = tr.hmat_to_pos_quat(T)
                # fs.tf_PSens = np.concatenate([pos, quat])
                fs.tf_PSens[0] = tf_x/1000 # in m
                fs.tf_PSens[1] = tf_y/1000 # in m
                fs.tf_PSens[2] = tf_z/1000 # in m
                fs.resp_switch[CANID.CANID_TF_PSENS_TRAN_RESP] = True  # 收到就立起來
            else:
                self.logger.warning(
                    f"Received tf_PSens for unknown finger ID: {finger_id}"
                )

    def _update_tf_PSens_rot(self, data: bytearray):
        """解析CAN封包,更新tf_PSens"""
        if len(data) < 8:
            self.logger.warning("Invalid TF PSens response length")
            return
        try:
            finger_id = FingerID(data[0])
        except ValueError:
            self.logger.warning(f"Unknown finger_id: {data[0]}")
            return

        tf_roll = self._two_bytes_to_float(
            data[1], data[2], CANDataResolution.CAN_TF_ROT_RESOLUTION
        )
        tf_pitch = self._two_bytes_to_float(
            data[3], data[4], CANDataResolution.CAN_TF_ROT_RESOLUTION
        )
        tf_yaw = self._two_bytes_to_float(
            data[5], data[6], CANDataResolution.CAN_TF_ROT_RESOLUTION
        )

        # tf_x = self._one_byte_to_float(
        #     data[1], CANDataResolution.CAN_TF_TRANS_RESOLUTION, True
        # )
        # tf_y = self._one_byte_to_float(
        #     data[2], CANDataResolution.CAN_TF_TRANS_RESOLUTION, True
        # )
        # tf_z = self._one_byte_to_float(
        #     data[3], CANDataResolution.CAN_TF_TRANS_RESOLUTION, True
        # )

        # tf_roll = self._one_byte_to_float(
        #     data[4], CANDataResolution.CAN_TF_ROT_RESOLUTION, True
        # )

        # tf_pitch = self._one_byte_to_float(
        #     data[5], CANDataResolution.CAN_TF_ROT_RESOLUTION, True
        # )

        # tf_yaw = self._one_byte_to_float(
        #     data[6], CANDataResolution.CAN_TF_ROT_RESOLUTION, True
        # )

        eular = np.array([tf_yaw, tf_pitch, tf_roll])
        quat = tr.euler_to_quat(eular, "ZYX")

        with self._lock:
            if finger_id in self.fingers:
                fs = self.fingers[finger_id]
                # pos, quat = tr.hmat_to_pos_quat(T)
                # fs.tf_PSens = np.concatenate([pos, quat])
                fs.tf_PSens[3] = quat[0]  # qw
                fs.tf_PSens[4] = quat[1]  # qx
                fs.tf_PSens[5] = quat[2]  # qy
                fs.tf_PSens[6] = quat[3]  # qz
                fs.resp_switch[CANID.CANID_TF_PSENS_TRAN_RESP] = True  # 收到就立起來
            else:
                self.logger.warning(
                    f"Received tf_PSens for unknown finger ID: {finger_id}"
                )

    # ────────────── 其他 ─────────────────────
    def set_hand_online(self, value: bool):
        with self._lock:
            self.is_hand_online = value

    def get_hand_online(self) -> bool:
        with self._lock:
            return self.is_hand_online

    def get_finger_state(self, finger_id: FingerID) -> FingerState:
        """Thread-safe 取得手指狀態的副本"""
        with self._lock:
            fs = self.fingers[finger_id]
            # 純資料, 直接回傳副本即可
            return copy.deepcopy(fs)

    def get_max_stall(self, finger_id: FingerID) -> float:
        """"""
        with self._lock:
            return self.fingers[finger_id].max_stalled_level

    def is_all_traj_done(self, finger_ids: list[FingerID]) -> bool:
        """"""
        with self._lock:
            return all(self.fingers[fid].traj_done for fid in finger_ids)

    def reset_traj_done(self, finger_ids: list[FingerID]):
        """在觸發新軌跡前呼叫，避免殘留上次動作的 traj_done=True"""
        with self._lock:
            for fid in finger_ids:
                self.fingers[fid].traj_done = False


    # ── Ping 指令 ─────────────────────────────
    def ping(self, timeout: float = 0.5) -> bool:
        """
        主動送出 ping,並等待機器手回應 pong
        thread-safe,可在任意執行緒呼叫(watchdog timer / 建構子)。
        依賴 _can_read_loop 持續在背景讀取 CAN frame 並呼叫 update_from_can()。
        """
        with self._ping_lock:
            self._ping_event.clear()
            if not self.can_send_frame(
                can_id=CANID.CANID_PING,
                data=[0, 0, 0, 0, 0, 0, 0, 0],
            ):
                return False
            return self._ping_event.wait(timeout)

    # ── 控制命令 ──────────────────────────────

    def set_finger_mode(self, finger_id: FingerID, mode: FingerMode):
        """"""
        self.can_send_frame(
            can_id=CANID.CANID_FINGER_MODE,
            data=[finger_id, mode, 0, 0, 0, 0, 0, 0],
        )
        self.logger.debug("Setting finger mode")

    def set_mode_trigger(self, trig_dict: dict[FingerID, bool]):
        """"""
        trig = 0
        for fid, active in trig_dict.items():
            if active:
                trig |= 1 << int(fid)

        self.can_send_frame(
            can_id=CANID.CANID_FINGER_MODE_TRIG,
            data=[trig, 0, 0, 0, 0, 0, 0, 0],
        )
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

        u_time, l_time = self._float_to_2bytes(
            time, CANDataResolution.CAN_TIME_RESOLUTION
        )

        u_pos, l_pos = self._float_to_2bytes(
            position, CANDataResolution.CAN_POS_RESOLUTION
        )

        u_vel, l_vel = self._float_to_2bytes(
            velocity, CANDataResolution.CAN_VEL_RESOLUTION
        )

        self.can_send_frame(
            can_id=CANID.CANID_JOINT_POS_CMD,
            data=[finger_id, joint_id, l_time, u_time, l_pos, u_pos, l_vel, u_vel],
        )
        self.logger.debug("Setting position command")

    def set_pos_cmd_enable(self, enable_dict: dict[FingerID, bool]):
        """"""
        trig = 0
        for fid, active in enable_dict.items():
            if active:
                trig |= 1 << int(fid)

        self.can_send_frame(
            can_id=CANID.CANID_JOINT_POS_CMD_ENABLE,
            data=[trig, 0, 0, 0, 0, 0, 0, 0],
        )
        self.logger.debug("Setting mode trigger")

    def set_contact_info(
        self,
        finger_id: FingerID,
        wrench_basis: list[bool],
        x: float,
        y: float,
        z: float,
        roll: float,
        pitch: float,
        yaw: float,
    ):
        """in m, rad and ZYX order"""
        wrench_byte = 0
        for i, flag in enumerate(reversed(wrench_basis)):
            if flag:
                wrench_byte |= 1 << i

        # x_byte = self._float_to_byte(x, CANDataResolution.CAN_TF_TRANS_RESOLUTION)
        # y_byte = self._float_to_byte(y, CANDataResolution.CAN_TF_TRANS_RESOLUTION)
        # z_byte = self._float_to_byte(z, CANDataResolution.CAN_TF_TRANS_RESOLUTION)
        # roll_byte = self._float_to_byte(roll, CANDataResolution.CAN_TF_ROT_RESOLUTION)
        # pitch_byte = self._float_to_byte(pitch, CANDataResolution.CAN_TF_ROT_RESOLUTION)
        # yaw_byte = self._float_to_byte(yaw, CANDataResolution.CAN_TF_ROT_RESOLUTION)

        # translation in mm
        x_msb, x_lsb = self._float_to_2bytes(
            x*1000.0, CANDataResolution.CAN_TF_TRANS_RESOLUTION
        )
        y_msb, y_lsb = self._float_to_2bytes(
            y*1000.0, CANDataResolution.CAN_TF_TRANS_RESOLUTION
        )
        z_msb, z_lsb = self._float_to_2bytes(
            z*1000.0, CANDataResolution.CAN_TF_TRANS_RESOLUTION
        )
        roll_msb, roll_lsb = self._float_to_2bytes(
            roll, CANDataResolution.CAN_TF_ROT_RESOLUTION
        )
        pitch_msb, pitch_lsb = self._float_to_2bytes(
            pitch, CANDataResolution.CAN_TF_ROT_RESOLUTION
        )
        yaw_msb, yaw_lsb = self._float_to_2bytes(
            yaw, CANDataResolution.CAN_TF_ROT_RESOLUTION
        )

        self.can_send_frame(
            can_id=CANID.CANID_FINGER_CONT_INFO_TRAN,
            data=[
                finger_id,
                wrench_byte,
                x_lsb,
                x_msb,
                y_lsb,
                y_msb,
                z_lsb,
                z_msb,
            ],
        )

        self.can_send_frame(
            can_id=CANID.CANID_FINGER_CONT_INFO_ROT,
            data=[
                finger_id,
                wrench_byte,
                roll_lsb,
                roll_msb,
                pitch_lsb,
                pitch_msb,
                yaw_lsb,
                yaw_msb,
            ],
        )

        # self.logger.debug("Setting contact_info")

    def set_wrench_f(self, finger_id: FingerID, f_x: float, f_y: float, f_z: float):
        """Force in N"""
        u_fx, l_fx = self._float_to_2bytes(f_x, CANDataResolution.CAN_FORCE_RESOLUTION)
        u_fy, l_fy = self._float_to_2bytes(f_y, CANDataResolution.CAN_FORCE_RESOLUTION)
        u_fz, l_fz = self._float_to_2bytes(f_z, CANDataResolution.CAN_FORCE_RESOLUTION)
        self.can_send_frame(
            can_id=CANID.CANID_FINGER_FORCE_CMD,
            data=[finger_id, l_fx, u_fx, l_fy, u_fy, l_fz, u_fz, 0],
        )
        # self.logger.debug("Setting wrench F")

    def set_wrench_tau(
        self, finger_id: FingerID, tau_x: float, tau_y: float, tau_z: float
    ):
        """Torque in N-mm"""
        u_tau_x, l_tau_x = self._float_to_2bytes(
            tau_x, CANDataResolution.CAN_TORQUE_RESOLUTION
        )
        u_tau_y, l_tau_y = self._float_to_2bytes(
            tau_y, CANDataResolution.CAN_TORQUE_RESOLUTION
        )
        u_tau_z, l_tau_z = self._float_to_2bytes(
            tau_z, CANDataResolution.CAN_TORQUE_RESOLUTION
        )
        self.can_send_frame(
            can_id=CANID.CANID_FINGER_TORQUE_CMD,
            data=[
                finger_id,
                l_tau_x,
                u_tau_x,
                l_tau_y,
                u_tau_y,
                l_tau_z,
                u_tau_z,
                0,
            ],
        )

        # self.logger.debug("Setting wrench Tau")

    def set_wrench_trigger(self, trig_dict: dict[FingerID, bool]):
        """"""
        trig = 0
        for fid, active in trig_dict.items():
            if active:
                trig |= 1 << int(fid)

        self.can_send_frame(
            can_id=CANID.CANID_FINGER_WRENCH_CMD_TRIG,
            data=[trig, 0, 0, 0, 0, 0, 0, 0],
        )
        # self.logger.debug("Setting wrench trigger")

    def set_grav_in_palm(self, grav_vec: list[float]):
        """"""
        u_gx, l_gx = self._float_to_2bytes(
            grav_vec[0], CANDataResolution.CAN_GRAV_RESOLUTION
        )
        u_gy, l_gy = self._float_to_2bytes(
            grav_vec[1], CANDataResolution.CAN_GRAV_RESOLUTION
        )
        u_gz, l_gz = self._float_to_2bytes(
            grav_vec[2], CANDataResolution.CAN_GRAV_RESOLUTION
        )
        self.can_send_frame(
            can_id=CANID.CANID_GRAV_IN_PALM,
            data=[l_gx, u_gx, l_gy, u_gy, l_gz, u_gz, 0, 0],
        )
        # self.logger.debug("Setting gravity vector in palm")

    def set_stalled_param(
        self,
        finger_id: FingerID,
        time_thrld: float,
        pos_thrld: float,
        vel_thrld: float,
        tau_thrld: float,
    ):
        t = self._float_to_byte(time_thrld, CANDataResolution.CAN_UNIT_BYTE_RESOLUTION)
        pos = self._float_to_byte(pos_thrld, CANDataResolution.CAN_UNIT_BYTE_RESOLUTION)
        vel = self._float_to_byte(vel_thrld, CANDataResolution.CAN_UNIT_BYTE_RESOLUTION)
        tau = self._float_to_byte(tau_thrld, CANDataResolution.CAN_UNIT_BYTE_RESOLUTION)
        self.can_send_frame(
            can_id=CANID.CANID_SETTING_STALLED_PARAM,
            data=[finger_id, t, pos, vel, tau, 0, 0, 0],
        )
        self.logger.debug("Setting stalled param")

    def set_finger_state_resp_freq(
        self, switch_dict: dict[FingerID, bool], freq: float
    ):
        "freq in Hz"
        switch = 0
        # 先取得原狀態
        with self._lock:
            for fid, finger_state in self.fingers.items():
                if finger_state.resp_switch[CANID.CANID_FINGER_STATE_RESP]:
                    switch |= 1 << int(fid)
            # 更改為新狀態
            for fid, active in switch_dict.items():
                if active:
                    switch |= 1 << int(fid)
                    self.fingers[fid].resp_switch[CANID.CANID_FINGER_STATE_RESP] = True
                else:
                    switch &= ~(1 << int(fid))  # 清除對應 bit
                    self.fingers[fid].resp_switch[
                        CANID.CANID_FINGER_STATE_RESP
                    ] = False  # 直接更新狀態

        frequency = self._float_to_byte(
            freq, CANDataResolution.CAN_RESP_FREQ_RESOLUTION
        )
        self.can_send_frame(
            can_id=CANID.CANID_SETTING_RESP_FINGER_STATE,
            data=[switch, frequency, 0, 0, 0, 0, 0, 0],
        )
        self.logger.debug("Setting finger state resp. freq")

    def set_joint_state_resp_freq(self, switch_dict: dict[FingerID, bool], freq: float):
        "freq in Hz"
        switch = 0
        # 先取得原狀態
        with self._lock:
            for fid, finger_state in self.fingers.items():
                if finger_state.resp_switch[CANID.CANID_JOINT_STATE_RESP]:
                    switch |= 1 << int(fid)
            # 更改為新狀態
            for fid, active in switch_dict.items():
                if active:
                    switch |= 1 << int(fid)
                    self.fingers[fid].resp_switch[CANID.CANID_JOINT_STATE_RESP] = True
                else:
                    switch &= ~(1 << int(fid))  # 清除對應 bit
                    self.fingers[fid].resp_switch[
                        CANID.CANID_JOINT_STATE_RESP
                    ] = False  # 直接更新狀態

        frequency = self._float_to_byte(
            freq, CANDataResolution.CAN_RESP_FREQ_RESOLUTION
        )
        self.can_send_frame(
            can_id=CANID.CANID_SETTING_RESP_JOINT_STATE,
            data=[switch, frequency, 0, 0, 0, 0, 0, 0],
        )
        self.logger.debug("Setting joint state resp. freq")

    def set_tf_PSens_resp_freq(self, switch_dict: dict[FingerID, bool], freq: float):
        "freq in Hz"
        switch = 0
        # 先取得原狀態
        with self._lock:
            for fid, finger_state in self.fingers.items():
                if finger_state.resp_switch[CANID.CANID_TF_PSENS_TRAN_RESP]:
                    switch |= 1 << int(fid)
            # 更改為新狀態
            for fid, active in switch_dict.items():
                if active:
                    switch |= 1 << int(fid)
                    self.fingers[fid].resp_switch[
                        CANID.CANID_TF_PSENS_TRAN_RESP
                    ] = True  # 直接更新狀態
                else:
                    switch &= ~(1 << int(fid))  # 清除對應 bit
                    self.fingers[fid].resp_switch[
                        CANID.CANID_TF_PSENS_TRAN_RESP
                    ] = False  # 直接更新狀態

        frequency = self._float_to_byte(
            freq, CANDataResolution.CAN_RESP_FREQ_RESOLUTION
        )
        self.can_send_frame(
            can_id=CANID.CANID_SETTING_RESP_TFPSENS,
            data=[switch, frequency, 0, 0, 0, 0, 0, 0],
        )
        self.logger.debug("Setting tf_PSens resp. freq")

    def _float_to_byte(self, value: float, resolution: float) -> int:
        INT8_MAX = 127
        INT8_MIN = -128
        quantized = int(value / resolution)
        clamped = max(INT8_MIN, min(INT8_MAX, quantized))
        unsigned = clamped & 0xFF
        byte = unsigned & 0xFF
        return byte

    def _float_to_2bytes(self, value: float, resolution: float) -> tuple[int, int]:
        INT16_MAX = 32767
        INT16_MIN = -32768
        quantized = int(value / resolution)
        clamped = max(INT16_MIN, min(INT16_MAX, quantized))
        unsigned = clamped & 0xFFFF
        lsb = unsigned & 0xFF
        msb = (unsigned >> 8) & 0xFF
        return msb, lsb

    def _two_bytes_to_float(self, lsb: int, msb: int, resolution: float) -> float:
        """逆向還原"""
        unsigned = (msb << 8) | lsb

        # 還原 2 補數有號數
        if unsigned >= 0x8000:
            # 表示 unsigned 的最高位是1, 實際上是負數
            signed = unsigned - 0x10000  # 還原為2補數 int
        else:
            signed = unsigned
        return signed * resolution

    def _one_byte_to_float(
        self, byte: int, resolution: float, signed: bool = True
    ) -> float:
        """
        還原單一 byte 表示的 float
        signed: True 代表有號數 (2補數)，False 代表無號數
        """
        if signed and byte >= 0x80:
            value = byte - 0x100
        else:
            value = byte
        return value * resolution

    def shutdown(self):
        self.ch.shutdown()
        os.system("sudo ifconfig can0 down")
        print("RobotHand CAN interface shutdown complete.")
