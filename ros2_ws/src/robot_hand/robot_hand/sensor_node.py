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
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
from dm_robotics.transformations import transformations as tr
from robot_interfaces.msg import (
    SensorInfo,
)  # 重新設計的 msg，包含 grasp_valid + wrench basis
from robot_interfaces.srv import SensorSetting  # 重新設計的 srv


@dataclass
class SensorData:
    wrench_basis: list = field(default_factory=lambda: [False] * 6)

    # [x, y, z, qw, qx, qy, qz] 旋轉使用四元數
    tf_SensC: np.ndarray = field(default_factory=lambda: np.zeros(7))
    tf_BC: np.ndarray = field(default_factory=lambda: np.zeros(7))


class Sensor:
    def __init__(self, driver=None):
        self._lock = threading.Lock()
        self.sensor_data: SensorData = SensorData()
        self.sensor_running = False
        self.driver = driver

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


class ThumbSensorDriver:
    """"""


# ─────────────────────────────────────────────
#  SensorNode
# ─────────────────────────────────────────────
class SensorNode(Node):

    PUBLISH_HZ = 100.0

    def __init__(self):
        super().__init__("sensor_node")
        self._cb_group = ReentrantCallbackGroup()

        # ── 感測器連線 ────────────────────────
        # 每種感測器對應一個 driver 物件，負責底層硬體溝通
        # 目前只有拇指感測器，未來可擴充
        self._thumb_sensor = Sensor(
            driver=ThumbSensorDriver()
        )  # ThumbSensorDriver內部用 TCP/IP 與感測器溝通
        # self._index_sensor = None
        # self._middle_sensor = None

        # ── 感測器模式 ────────────────────────
        # hand_control 透過 service 設定，決定當前要用哪種感測資料來源
        self._current_mode = SensorSetting.Request.IDLE
        self._mode_lock = threading.Lock()

        # ── TF2 Broadcaster ───────────────────
        # 負責發布接觸座標（SensC frame）給 hand_control 查詢
        self._tf_broadcaster = TransformBroadcaster(self)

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
        self._sensor_read_running = True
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
            if self._thumb_sensor.get_sensor_running():
                # pseudo: 透過 TCP/IP 讀取拇指感測器原始資料
                # pseudo: 更新 self._thumb_raw_data（加 lock 保護）, 從ThumbSensorDriver內部get()取得

                # 暫時寫死
                sensor_data = SensorData()
                sensor_data.wrench_basis = [True, True, True, True, True, True]
                tf_SensC_eular = [
                    0.0,
                    50.0,
                    3.0,
                    0.0,
                    0.0,
                    0.0,
                ]  # x,y,z,yaw,pitch,raw
                T = tr.poseuler_to_hmat(tf_SensC_eular, "ZYX")
                pos, quat = tr.hmat_to_pos_quat(T)
                sensor_data.tf_SensC = np.concatenate([pos, quat])

                tf_BC_eular = [
                    0.0,
                    -3.0,
                    -1.35,
                    0.0,
                    0.0,
                    0.0,
                ]  # x,y,z,yaw,pitch,raw
                T = tr.poseuler_to_hmat(tf_BC_eular, "ZYX")
                pos, quat = tr.hmat_to_pos_quat(T)
                sensor_data.tf_BC = np.concatenate([pos, quat])

                self._thumb_sensor.set_sensor_data(sensor_data)

                time.sleep(0.01)

                pass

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
        """根據當前模式，整合感測資料並發布"""
        mode = self._get_mode()

        if mode == SensorSetting.Request.IDLE:
            # 不發布任何資料
            return

        msg = SensorInfo()

        if mode == SensorSetting.Request.CONNECTOR_A:
            # 使用真實感測器資料
            # pseudo: 從 self._thumb_raw_data 取得資料
            thumb_data = self._thumb_sensor.get_sensor_data()

            if any(thumb_data.wrench_basis):  # 只要有任一元素為true就代表有成功接觸

                # 推送 tf_SensC of thumb
                t = TransformStamped()
                t.header.stamp = self.get_clock().now().to_msg()
                t.header.frame_id = "thumb_sensor"
                t.child_frame_id = "thumb_contact"
                t.transform.translation.x = thumb_data.tf_SensC[0]
                t.transform.translation.y = thumb_data.tf_SensC[1]
                t.transform.translation.z = thumb_data.tf_SensC[2]
                t.transform.rotation.w = thumb_data.tf_SensC[3]
                t.transform.rotation.x = thumb_data.tf_SensC[4]
                t.transform.rotation.y = thumb_data.tf_SensC[5]
                t.transform.rotation.z = thumb_data.tf_SensC[6]
                self._tf_broadcaster.sendTransform(t)

                # 推送 tf_BC of thumb
                t = TransformStamped()
                t.header.stamp = self.get_clock().now().to_msg()
                t.header.frame_id = "grasped_object"
                t.child_frame_id = "thumb_contact"
                t.transform.translation.x = thumb_data.tf_BC[0]
                t.transform.translation.y = thumb_data.tf_BC[1]
                t.transform.translation.z = thumb_data.tf_BC[2]
                t.transform.rotation.w = thumb_data.tf_BC[3]
                t.transform.rotation.x = thumb_data.tf_BC[4]
                t.transform.rotation.y = thumb_data.tf_BC[5]
                t.transform.rotation.z = thumb_data.tf_BC[6]
                self._tf_broadcaster.sendTransform(t)

                # 推送 tf_CthuCmid
                pose_eular_CthuCmid = np.array([0.0, 0.0, 2.5, 0.0, math.pi, 0.0])
                tf_CthuCmid = tr.poseuler_to_hmat(pose_eular_CthuCmid, "ZYX")
                pos, quat = tr.hmat_to_pos_quat(tf_CthuCmid)
                t = TransformStamped()
                t.header.stamp = self.get_clock().now().to_msg()
                t.header.frame_id = "thumb_contact"
                t.child_frame_id = "middle_contact"
                t.transform.translation.x = pos[0]
                t.transform.translation.y = pos[1]
                t.transform.translation.z = pos[2]
                t.transform.rotation.w = quat[0]
                t.transform.rotation.x = quat[1]
                t.transform.rotation.y = quat[2]
                t.transform.rotation.z = quat[3]
                self._tf_broadcaster.sendTransform(t)

                # msg 建立
                msg.is_object_deteced = True
                msg.thumb_wrench_basis = thumb_data.wrench_basis
                msg.index_wrench_basis = [True, True, True, True, True, True]
                msg.middle_wrench_basis = [False, False, False, False, False, False]
            else:
                msg.is_object_deteced = False
                msg.thumb_wrench_basis = [False, False, False, False, False, False]
                msg.index_wrench_basis = [False, False, False, False, False, False]
                msg.middle_wrench_basis = [False, False, False, False, False, False]

            pass
        elif mode == SensorSetting.Request.FAN:
            pass

        # self.get_logger().info("Publishing wrench_basis")
        self._sensor_pub.publish(msg)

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

    # ─────────────────────────────────────────
    #  Service Callback
    # ─────────────────────────────────────────
    def _setting_cb(self, request, response):
        """hand_control 要求切換感測器模式"""
        # pseudo: 根據 request.mode 切換模式
        self._set_mode(request.sensor_mode)
        # pseudo: 如果需要，啟動/關閉對應感測器連線
        if request.sensor_mode == SensorSetting.Request.CONNECTOR_A:
            """更改拇指感測器模式並啟用read loop"""
            self._thumb_sensor.set_sensor_running(True)
        else:
            """關閉拇指感測器"""
            self._thumb_sensor.set_sensor_running(False)

        # pseudo: 清空當前感測資料快取
        self._thumb_sensor.set_sensor_data(SensorData())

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


# ─────────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────────
def main(args=None):
    rclpy.init(args=args)
    sensor_node = SensorNode()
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
