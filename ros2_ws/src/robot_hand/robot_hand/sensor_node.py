import rclpy
from rclpy.node import Node
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
import threading
import time
import math
import numpy as np
from enum import IntEnum
from typing import Optional
from dataclasses import dataclass, field
import tf2_ros
from tf2_ros import TransformBroadcaster
from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener
from geometry_msgs.msg import TransformStamped
from dm_robotics.transformations import transformations as tr
from robot_hand_interfaces.msg import SensorInfo
from robot_hand_interfaces.srv import SensorSetting
from robot_hand.thumb_sensor.thumb_sensor_driver import ThumbSensorDriver

import numpy


@dataclass
class SensorData:
    wrench_basis: list = field(default_factory=lambda: [False] * 6)

    # [x, y, z, qw, qx, qy, qz] 旋轉使用四元數
    posquat_SensC: np.ndarray = field(default_factory=lambda: np.zeros(7))  # in mm
    posquat_ObjC: np.ndarray = field(default_factory=lambda: np.zeros(7))  # in mm


class Sensor:
    def __init__(self):
        self._lock = threading.Lock()
        self.sensor_data: SensorData = SensorData()
        self.sensor_running = False

    def set_sensor_data(self, data: SensorData):
        with self._lock:
            self.sensor_data = data

    def get_sensor_data(self) -> SensorData:
        with self._lock:
            return self.sensor_data

    def set_sensor_running(self, value: bool):
        with self._lock:
            self.sensor_running = value

    def get_sensor_running(self) -> bool:
        with self._lock:
            return self.sensor_running


class ThumbSensor(Sensor):
    def __init__(self, driver: ThumbSensorDriver):
        super().__init__()
        self.driver = driver

    def clear_all(self):
        self.set_sensor_data(SensorData())
        if self.driver is not None:
            self.driver.clear_data()


# ─────────────────────────────────────────────
#  SensorNode
# ─────────────────────────────────────────────
class SensorNode(Node):

    PUBLISH_HZ = 2.0
    READ_HZ = 4.0  # 略高於 publish  即可，保證每次 publish 都有新資料

    # 用於無感測器時的理論轉換, poseuler = [x, y, z, yaw, pitch, roll] in ZYX order, in mm and rad
    POSEULER_CONNECTOR_SRthu_Cthu = np.array([0.0, 54.0, 3.0, 0.0, 0.0, 0.0]) 
    POSEULER_CONNECTOR_OBJ_Cthu = np.array([0.0, -3.0, -1.25, 0.0, math.pi, 0.0])
    POSEULER_CONNECTOR_Cthu_Cmid = np.array([0.0, 0.0, 2.5, 0.0, math.pi, 0.0])

    POSEULER_FAN_SRthu_Cthu = np.array([0.0, 56.0, 3.0, 0.0, 0.0, 0.0])
    POSEULER_FAN_OBJ_Cthu = np.array([-25.0 - 17.0, -25.0 + 38.0, 0.0, math.radians(-95.0), 0.0, math.radians(-90.0)])
    POSEULER_FAN_OBJ_Cind = np.array([-25.0 + 15.0, 25.0 + 12.0, 0.0, math.radians(180.0), 0.0, math.radians(-90.0)])
    POSEULER_FAN_OBJ_Cmid = np.array([25.0 + 11.5, 25.0 - 19.0, 0.0, math.radians(90.0), 0.0, math.radians(-90.0)])

    def __init__(self, use_real_sensor: bool = False):
        super().__init__("sensor")
        self._cb_group = ReentrantCallbackGroup()

        self._use_real_sensor = use_real_sensor

        # ── 感測器連線 ────────────────────────
        # 每種感測器對應一個 driver 物件，負責底層硬體溝通
        # 目前只有拇指感測器，未來可擴充
        # 依據使用者選擇使用真實感測器或測試用假感測資料
        if use_real_sensor:
            self._thumb_sensor = ThumbSensor(
                # driver=ThumbSensorDriver(sensor_mode_host="192.168.137.245")  # 感測器IP(實驗室)
                driver=ThumbSensorDriver(sensor_mode_host="192.168.0.79")  # 感測器IP(手臂室)
            )  # ThumbSensorDriver內部用 TCP/IP 與感測器溝通
            self._thumb_sensor.driver.start()
        else:
            self._thumb_sensor = ThumbSensor(driver=None)

        if self._use_real_sensor and self._thumb_sensor.driver is not None:
            self._thumb_sensor.driver.set_mode_idle()

        # self._index_sensor = None
        # self._middle_sensor = None

        # ── 感測器模式 ────────────────────────
        # hand_control 透過 service 設定，決定當前要用哪種感測資料來源
        self._current_mode = SensorSetting.Request.IDLE
        self._mode_lock = threading.Lock()

        # ── TF2 Broadcaster ───────────────────
        # 負責發布接觸座標（SensC frame）給 hand_control 查詢
        self._tf_broadcaster = TransformBroadcaster(self)

        # ── TF2 Buffer and listener ───────────────────
        self._tf_buffer = Buffer()
        self._tf_listener = TransformListener(self._tf_buffer, self)

        # ── Publisher ─────────────────────────
        # 發布整合後的感測資訊給 hand_control 訂閱
        self._sensor_pub = self.create_publisher(
            SensorInfo,
            "sensor_info",
            10,
        )

        # ── Service Server ────────────────────
        # hand_control 透過此 service 要求切換感測器模式
        self._setting_server = self.create_service(
            SensorSetting,
            "sensor_setting",
            self._setting_cb,
            callback_group=self._cb_group,
        )

        # ── Timer ─────────────────────────────
        self._publish_timer = self.create_timer(
            1.0 / self.PUBLISH_HZ,
            self._publish_cb,
            callback_group=self._cb_group,
        )

        self._watchdog_timer = self.create_timer(
            2.0,
            self._watchdog_cb,
            callback_group=self._cb_group,
        )

        # ── 感測器讀取執行緒 ──────────────────
        # 各感測器獨立執行緒持續讀取，避免 blocking timer
        # 可擴增
        self._sensor_read_running = True  # shutdown 判斷用
        self._thumb_thread = threading.Thread(target=self._thumb_read_loop, daemon=True)
        # self._index_thread = threading.Thread(target=self._index_read_loop, daemon=True)
        # self._middle_thread = threading.Thread(
        #     target=self._middle_read_loop, daemon=True
        # )
        self._thumb_thread.start()
        # self._index_thread.start()
        # self._middle_thread.start()

        self.get_logger().info("sensor node ready.")

    # ─────────────────────────────────────────
    #  感測器讀取執行緒
    # ─────────────────────────────────────────
    def _thumb_read_loop(self):
        """持續從感測器讀取原始資料，更新內部狀態"""
        while rclpy.ok() and self._sensor_read_running:
            # 表示拇指感測器有啟用, 目前只有在夾接頭時啟用
            mode = self._get_mode()
            if self._thumb_sensor.get_sensor_running() and mode == SensorSetting.Request.CONNECTOR_A:
                # pseudo: 透過 TCP/IP 讀取拇指感測器原始資料
                # pseudo: 更新 self._thumb_raw_data（加 lock 保護）, 從ThumbSensorDriver內部get()取得
                sensor_data = SensorData()
                if self._use_real_sensor and self._thumb_sensor.driver is not None:

                    # data_filter = self._thumb_sensor.driver.get_sensor_data_filter()
                    data_raw = self._thumb_sensor.driver.get_sensor_data_raw()
                    # self.get_logger().debug(f"sensor_data_filter : {data_filter}")
                    # self.get_logger().debug(f"sensor_data_raw : {data_raw}")
                    data = data_raw

                    # if(data is not None):
                    #     self.get_logger().debug(f"sensor_data_tracking_status : {data.tracking_status}")

                    if (
                        data is not None
                        and data.tracking_status
                        and data.bottom_edge_center is not None
                        and data.rotation_angle is not None
                    ):
                        # 把 TransparentData 轉成 SensorData 格式

                        CONNECTOR_LENGTH = 14  # mm
                        yaw_rad = math.radians(data.rotation_angle)

                        object_x = (
                            data.bottom_edge_center[0]
                            - CONNECTOR_LENGTH * math.sin(yaw_rad) / 2
                        )
                        object_y = (
                            data.bottom_edge_center[1]
                            + CONNECTOR_LENGTH * math.cos(yaw_rad) / 2
                        )
                        contact_x = data.contact_centroid[0]
                        contact_y = data.contact_centroid[1]

                        # contact_x = data.bottom_edge_center[0]
                        # contact_y = data.bottom_edge_center[1]

                        R_obj_sens = np.array(
                            [
                                [np.cos(-yaw_rad), -np.sin(-yaw_rad)],
                                [np.sin(-yaw_rad), np.cos(-yaw_rad)],
                            ]
                        )
                        p_BC_in_sens = np.array(
                            [contact_x - object_x, contact_y - object_y]
                        )
                        p_BC_in_obj = R_obj_sens @ p_BC_in_sens
                        T_BC = tr.poseuler_to_hmat(
                            [p_BC_in_obj[0], p_BC_in_obj[1], -1.25, 0, 0, 0], "ZYX"
                        )  # 假設拇指都是接觸到接頭背面, 接頭一半厚度為1.25mm

                        pos_BC, quat_BC = tr.hmat_to_pos_quat(T_BC)
                        sensor_data.posquat_ObjC = np.concatenate([pos_BC, quat_BC])

                        T_SensC = tr.poseuler_to_hmat(
                            [contact_x, contact_y, 3, yaw_rad, 0, 0],
                            "ZYX",
                        )  # 接觸面與 sensor frame原點距離3mm, 為表層矽膠本身厚度
                        pos_SensC, quat_SensC = tr.hmat_to_pos_quat(T_SensC)
                        sensor_data.posquat_SensC = np.concatenate([pos_SensC, quat_SensC])

                        sensor_data.wrench_basis = [True, True, True, True, True, True]
                        self._thumb_sensor.set_sensor_data(sensor_data)
                    else:
                        sensor_data.wrench_basis = [
                            False,
                            False,
                            False,
                            False,
                            False,
                            False,
                        ]
                        self._thumb_sensor.set_sensor_data(sensor_data)
                else:
                    # 理論寫死的接觸
                    sensor_data.wrench_basis = [True, True, True, True, True, True]

                    T = tr.poseuler_to_hmat(self.POSEULER_CONNECTOR_SRthu_Cthu, "ZYX")
                    pos, quat = tr.hmat_to_pos_quat(T)
                    sensor_data.posquat_SensC = np.concatenate([pos, quat])

                    T = tr.poseuler_to_hmat(self.POSEULER_CONNECTOR_OBJ_Cthu, "ZYX")
                    pos, quat = tr.hmat_to_pos_quat(T)
                    sensor_data.posquat_ObjC = np.concatenate([pos, quat])

                    self._thumb_sensor.set_sensor_data(sensor_data)
            elif self._thumb_sensor.get_sensor_running() and mode == SensorSetting.Request.FAN:
                # 理論寫死的接觸
                sensor_data = SensorData()
                sensor_data.wrench_basis = [True, True, True, True, True, True]

                T = tr.poseuler_to_hmat(self.POSEULER_FAN_SRthu_Cthu, "ZYX")
                pos, quat = tr.hmat_to_pos_quat(T)
                sensor_data.posquat_SensC = np.concatenate([pos, quat])

                T = tr.poseuler_to_hmat(self.POSEULER_FAN_OBJ_Cthu, "ZYX")
                pos, quat = tr.hmat_to_pos_quat(T)
                sensor_data.posquat_ObjC = np.concatenate([pos, quat])

                self._thumb_sensor.set_sensor_data(sensor_data)
            
            else:
                # time.sleep(1 / self.READ_HZ)
                pass

            time.sleep(1 / self.READ_HZ)

    # def _index_read_loop(self):
    #     """持續從感測器讀取原始資料，更新內部狀態"""
    #     while self._running:
    #         # pseudo: 透過 TCP/IP 讀取拇指感測器原始資料
    #         # pseudo: 更新 self._thumb_raw_data（加 lock 保護）
    #         pass

    # def _middle_read_loop(self):
    #     """持續從感測器讀取原始資料，更新內部狀態"""
    #     while self._running:
    #         # pseudo: 透過 TCP/IP 讀取拇指感測器原始資料
    #         # pseudo: 更新 self._thumb_raw_data（加 lock 保護）
    #         pass

    # ─────────────────────────────────────────
    #  Publish Timer Callback
    # ─────────────────────────────────────────
    def _publish_cb(self):
        """根據當前模式(depend on 被抓物)，整合感測資料並發布"""
        mode = self._get_mode()

        if mode == SensorSetting.Request.IDLE:
            # 不發布任何資料
            return

        msg = SensorInfo()

        if mode == SensorSetting.Request.CONNECTOR_A:
            '''從 self._thumb_sensor 取得資料, middle_sensor 與 index_sensor 無感測器資料, 使用 pose_eular_CthuCmid 的理論值'''
            # pseudo: 從 self._thumb_raw_data 取得資料
            thumb_data = self._thumb_sensor.get_sensor_data()

            if any(thumb_data.wrench_basis):  # 只要有任一元素為true就代表有成功接觸

                # 推送 tf_SensC of thumb
                t = self._make_tf("thumb_sensor", "thumb_contact", thumb_data.posquat_SensC)
                self._tf_broadcaster.sendTransform(t)
                # t = TransformStamped()
                # t.header.stamp = self.get_clock().now().to_msg()
                # t.header.frame_id = "thumb_sensor"
                # t.child_frame_id = "thumb_contact"
                # t.transform.translation.x = thumb_data.posquat_SensC[0] / 1000  # in m
                # t.transform.translation.y = thumb_data.posquat_SensC[1] / 1000  # in m
                # t.transform.translation.z = thumb_data.posquat_SensC[2] / 1000  # in m
                # t.transform.rotation.w = thumb_data.posquat_SensC[3]
                # t.transform.rotation.x = thumb_data.posquat_SensC[4]
                # t.transform.rotation.y = thumb_data.posquat_SensC[5]
                # t.transform.rotation.z = thumb_data.posquat_SensC[6]
                # self._tf_broadcaster.sendTransform(t)

                

                # 推送 tf_BC of thumb
                # 實際上因為frame tree 為樹狀結構, 必須推送 tf_CB of thumb

                # 先把 tf_BC 還原成齊次矩陣
                pos_ObjC = thumb_data.posquat_ObjC[0:3]
                quat_ObjC = thumb_data.posquat_ObjC[3:7]  # [qw, qx, qy, qz]
                T_ObjC = tr.pos_quat_to_hmat(pos_ObjC, quat_ObjC)
                # 求逆得到 T_CB
                T_CObj = tr.hmat_inv(T_ObjC)
                pos_CObj, quat_CObj = tr.hmat_to_pos_quat(T_CObj)
                # 發布 grasped_object to thumb_contact的轉換
                t = self._make_tf("thumb_contact", "grasped_object", np.concatenate([pos_CObj, quat_CObj]))
                self._tf_broadcaster.sendTransform(t)
                # t = TransformStamped()
                # t.header.stamp = self.get_clock().now().to_msg()
                # t.header.frame_id = "thumb_contact"
                # t.child_frame_id = "grasped_object"
                # t.transform.translation.x = pos_CObj[0] / 1000
                # t.transform.translation.y = pos_CObj[1] / 1000
                # t.transform.translation.z = pos_CObj[2] / 1000
                # t.transform.rotation.w = quat_CObj[0]
                # t.transform.rotation.x = quat_CObj[1]
                # t.transform.rotation.y = quat_CObj[2]
                # t.transform.rotation.z = quat_CObj[3]
                # self._tf_broadcaster.sendTransform(t)

                # 推送 tf_CthuCmid
                # pose_eular_CthuCmid = np.array([0.0, 0.0, 2.5, 0.0, math.pi, 0.0])
                tf_CthuCmid = tr.poseuler_to_hmat(self.POSEULER_CONNECTOR_Cthu_Cmid, "ZYX")
                pos_CthuCmid, quat_CthuCmid = tr.hmat_to_pos_quat(tf_CthuCmid)
                t = self._make_tf("thumb_contact", "middle_contact", np.concatenate([pos_CthuCmid, quat_CthuCmid]))
                self._tf_broadcaster.sendTransform(t)
                # t = TransformStamped()
                # t.header.stamp = self.get_clock().now().to_msg()
                # t.header.frame_id = "thumb_contact"
                # t.child_frame_id = "middle_contact"
                # t.transform.translation.x = pos_CthuCmid[0] / 1000
                # t.transform.translation.y = pos_CthuCmid[1] / 1000
                # t.transform.translation.z = pos_CthuCmid[2] / 1000
                # t.transform.rotation.w = quat_CthuCmid[0]
                # t.transform.rotation.x = quat_CthuCmid[1]
                # t.transform.rotation.y = quat_CthuCmid[2]
                # t.transform.rotation.z = quat_CthuCmid[3]
                # self._tf_broadcaster.sendTransform(t)

                msg.is_object_deteced = True
                msg.thumb_wrench_basis = thumb_data.wrench_basis
                msg.index_wrench_basis = [False, False, False, False, False, False]
                msg.middle_wrench_basis = [True, True, True, True, True, True]
            else:
                msg.is_object_deteced = False
                msg.thumb_wrench_basis = [False, False, False, False, False, False]
                msg.index_wrench_basis = [False, False, False, False, False, False]
                msg.middle_wrench_basis = [False, False, False, False, False, False]

            pass
        elif mode == SensorSetting.Request.FAN:
            '''從 self._thumb_sensor, 取得資料
            middle_sensor 與 index_sensor 無感測器資料, 使用 POSEULER_FAN_OBJ_Cind,  POSEULER_FAN_OBJ_Cmid的理論值'''
            thumb_data = self._thumb_sensor.get_sensor_data()

            if any(thumb_data.wrench_basis):
                # 發布拇指接觸對拇指感測器轉換, 由 thumb_data.posquat_SensC 提供
                t = self._make_tf("thumb_sensor", "thumb_contact", thumb_data.posquat_SensC)
                self._tf_broadcaster.sendTransform(t)

                # 發布物體對拇指接觸轉換
                pos_ObjC = thumb_data.posquat_ObjC[0:3]
                quat_ObjC = thumb_data.posquat_ObjC[3:7]  # [qw, qx, qy, qz]
                T_ObjC = tr.pos_quat_to_hmat(pos_ObjC, quat_ObjC)
                # 求逆得到 T_CB
                T_CObj = tr.hmat_inv(T_ObjC)
                pos_CObj, quat_CObj = tr.hmat_to_pos_quat(T_CObj)
                # 發布
                t = self._make_tf("thumb_contact", "grasped_object", np.concatenate([pos_CObj, quat_CObj]))
                self._tf_broadcaster.sendTransform(t)

                # 發布食指接觸對物體轉換
                tf_ObjCind = tr.poseuler_to_hmat(self.POSEULER_FAN_OBJ_Cind, "ZYX")
                pos_ObjCind, quat_ObjCind = tr.hmat_to_pos_quat(tf_ObjCind)
                t = self._make_tf("grasped_object", "index_contact", np.concatenate([pos_ObjCind, quat_ObjCind]))
                self._tf_broadcaster.sendTransform(t)

                # 發布中指接觸對物體轉換
                tf_ObjCmid = tr.poseuler_to_hmat(self.POSEULER_FAN_OBJ_Cmid, "ZYX")
                pos_ObjCmid, quat_ObjCmid = tr.hmat_to_pos_quat(tf_ObjCmid)
                t = self._make_tf("grasped_object", "middle_contact", np.concatenate([pos_ObjCmid, quat_ObjCmid]))
                self._tf_broadcaster.sendTransform(t)

                msg.is_object_deteced = True
                msg.thumb_wrench_basis = thumb_data.wrench_basis
                msg.index_wrench_basis = [True, True, True, True, True, True]
                msg.middle_wrench_basis = [True, True, True, True, True, True]
            else:
                msg.is_object_deteced = False
                msg.thumb_wrench_basis = [False, False, False, False, False, False]
                msg.index_wrench_basis = [False, False, False, False, False, False]
                msg.middle_wrench_basis = [False, False, False, False, False, False]

        # self.get_logger().info("Publishing wrench_basis")
        self._sensor_pub.publish(msg)

    # ─────────────────────────────────────────
    #  Helper function to create TransformStamped from posquat
    # ─────────────────────────────────────────
    def _make_tf(
        self, header_frame: str, child_frame: str, posquat: np.ndarray
    ) -> TransformStamped:
        '''posquat = [x, y, z, qw, qx, qy, qz], translation in mm, rotation in quaternion'''
        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = header_frame
        t.child_frame_id = child_frame
        t.transform.translation.x = float(posquat[0]) * 0.001 # convert to m
        t.transform.translation.y = float(posquat[1]) * 0.001 # convert to m
        t.transform.translation.z = float(posquat[2]) * 0.001 # convert to m
        t.transform.rotation.w = float(posquat[3])
        t.transform.rotation.x = float(posquat[4])
        t.transform.rotation.y = float(posquat[5])
        t.transform.rotation.z = float(posquat[6])
        return t

    # ─────────────────────────────────────────
    #  WatchDog Timer Callback
    # ─────────────────────────────────────────
    def _watchdog_cb(self):
        """如果 hand_control node 消失，自動回到 IDLE"""
        node_names = self.get_node_names()
        if "hand_control" not in node_names:
            if self._get_mode() != SensorSetting.Request.IDLE:
                self.get_logger().warn(
                    "hand_control node not found, resetting sensor mode to IDLE."
                )
                self._set_mode(SensorSetting.Request.IDLE)
                self._thumb_sensor.set_sensor_running(False)
                # self._index_sensor.set_sensor_running(False)
                # self._middle_sensor.set_sensor_running(False)
                if self._thumb_sensor.driver is not None:
                    self._thumb_sensor.driver.set_mode_idle()

    # ─────────────────────────────────────────
    #  Service Callback
    # ─────────────────────────────────────────
    def _setting_cb(self, request, response):
        """hand_control 要求切換感測器模式(depend on 抓取物), 依據不同抓取物決定要開那些sensor(即使是假想sensor)"""
        self.get_logger().info(f"sensor mode set to {request.sensor_mode}")

        # pseudo: 根據 request.mode 切換模式
        self._set_mode(request.sensor_mode)

        # pseudo: 如果需要，啟動/關閉對應感測器連線
        if request.sensor_mode == SensorSetting.Request.CONNECTOR_A:
            """啟用拇指read loop"""
            self._thumb_sensor.set_sensor_running(True)
            if self._use_real_sensor and self._thumb_sensor.driver is not None:
                self._thumb_sensor.driver.set_mode_transparent()
        elif request.sensor_mode == SensorSetting.Request.FAN:
            """啟用拇指 read loop"""
            self._thumb_sensor.set_sensor_running(True)
        else:
            """關閉所有手指感測器"""
            self._thumb_sensor.set_sensor_running(False)
            # self._index_sensor.set_sensor_running(False)
            # self._middle_sensor.set_sensor_running(False)
            if self._use_real_sensor and self._thumb_sensor.driver is not None:
                self._thumb_sensor.driver.set_mode_idle()

        # pseudo: 清空當前感測資料快取
        self._thumb_sensor.clear_all()

        response.success = True
        return response

    # ─────────────────────────────────────────
    #  Thread-safe 存取
    # ─────────────────────────────────────────
    def _get_mode(self):
        with self._mode_lock:
            return self._current_mode

    def _set_mode(self, mode):
        with self._mode_lock:
            self._current_mode = mode

    # ─────────────────────────────────────────
    #  Shutdown
    # ─────────────────────────────────────────
    def shutdown(self):
        self._sensor_read_running = False
        self._thumb_thread.join(timeout=2.0)
        # pseudo: 關閉各感測器連線
        if self._use_real_sensor and self._thumb_sensor.driver is not None:
            self._thumb_sensor.driver.stop()


# ─────────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────────
def main(args=None):
    rclpy.init(args=args)

    print("選擇感測器模式：")
    print("  1: 寫死假資料（測試用）")
    print("  2: 真實感測器(TCP)")
    while True:
        choice = input("請輸入 1 或 2 :").strip()
        if choice in ("1", "2"):
            break
        print("無效輸入，請重新輸入")
    use_real_sensor = choice == "2"

    sensor_node = SensorNode(use_real_sensor=use_real_sensor)
    executor = MultiThreadedExecutor()
    executor.add_node(sensor_node)
    try:
        executor.spin()
    finally:
        sensor_node.shutdown()
        executor.shutdown()
        sensor_node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
