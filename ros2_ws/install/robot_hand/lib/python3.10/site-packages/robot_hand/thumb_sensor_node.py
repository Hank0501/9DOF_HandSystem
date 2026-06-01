import rclpy
from rclpy.node import Node
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from robot_interfaces.msg import ThumbSensorInfo
from robot_interfaces.srv import ThumbSensorSetting
import math
import threading


class ThumbSensor(Node):

    def __init__(self):
        super().__init__("thumb_sensor")  # node name

        self._cb_group = ReentrantCallbackGroup()

        self._sensor_mode = ThumbSensorSetting.Request.IDLE
        self._sensor_mode_lock = threading.Lock()

        # ── Sensor publisher ───────────────────
        # ─────────────────────────────────────────────
        self.publisher_ = self.create_publisher(
            ThumbSensorInfo,
            "sensor_info",
            10,
            callback_group=self._cb_group,
        )

        # ── Service server ───────────────────
        # ─────────────────────────────────────────────
        self._sensor_mode_server = self.create_service(
            ThumbSensorSetting,
            "thumb_sensor_setting",
            self._set_sensor_mode_cb,
            callback_group=self._cb_group,
        )

        # ── Timer ───────────────────
        # ─────────────────────────────────────────────
        timer_period = 0.1  # seconds
        self.timer = self.create_timer(
            timer_period,
            self._sensor_timer_callback,
            callback_group=self._cb_group,
        )

        self._watchdog_timer = self.create_timer(
            2.0,
            self._watchdog_cb,
            callback_group=self._cb_group,
        )

        self.get_logger().info("thumb_sensor node ready")

    # ─────────────────────────────────────────
    #  Timer Callback (OK)
    # ─────────────────────────────────────────
    def _sensor_timer_callback(self):

        # 移至 thumb_sensor node
        # Schmitt trigger
        # with self._sensor_lock:
        #     if any(msg.wrench_basis):
        #         self._contact_count = min(
        #             self._contact_count + 1, self.CONTACT_CONFIRM_N
        #         )
        #         if self._contact_count >= self.CONTACT_CONFIRM_N:
        #             self._sensor_data = msg
        #             self.get_logger().debug(f"{msg}")
        #             self.get_logger().debug("Sensor data confirmed")
        #     else:
        #         self._contact_count = max(self._contact_count - 1, -1)
        #         if self._contact_count < 0:
        #             self._sensor_data = None
        with self._sensor_mode_lock:
            mode = self._sensor_mode

        if mode == ThumbSensorSetting.Request.IDLE:
            return  # 不做任何事，也不發布
        elif mode == ThumbSensorSetting.Request.TRANSPARNET_ONLY:
            msg = ThumbSensorInfo()
            msg.wrench_basis = [True, True, True, True, True, True]
            msg.tf_sensc_x = 0.0
            msg.tf_sensc_y = 50.0  # 53.9
            msg.tf_sensc_z = 3.0
            msg.tf_sensc_roll = 0.0 * math.pi / 180.0
            msg.tf_sensc_pitch = 0.0 * math.pi / 180.0
            msg.tf_sensc_yaw = 0.0 * math.pi / 180.0
            self.publisher_.publish(msg)
            self.get_logger().info("Publishing wrench_basis")

    def _watchdog_cb(self):
        """如果 hand_control node 消失，自動回到 IDLE"""
        node_names = self.get_node_names()
        if "hand_control" not in node_names:
            with self._sensor_mode_lock:
                if self._sensor_mode != ThumbSensorSetting.Request.IDLE:
                    self.get_logger().warn(
                        "hand_control node not found, resetting sensor mode to IDLE."
                    )
                    self._sensor_mode = ThumbSensorSetting.Request.IDLE

    # ─────────────────────────────────────────
    #  Service Server Callback
    # ─────────────────────────────────────────
    def _set_sensor_mode_cb(self, request, response):
        mode = request.sensor_mode

        # 檢查是否為合法的 mode 值
        valid_modes = [
            ThumbSensorSetting.Request.IDLE,
            ThumbSensorSetting.Request.MARKER_ONLY,
            ThumbSensorSetting.Request.TRANSPARNET_ONLY,
            ThumbSensorSetting.Request.FUSION,
        ]
        if mode not in valid_modes:
            self.get_logger().warn(f"Unknown sensor mode: {mode}")
            response.success = False
            return response

        with self._sensor_mode_lock:
            self._sensor_mode = mode

        # 使用TCP/IP socket設定感測器

        self.get_logger().info(f"Sensor mode set to {mode}")
        response.success = True
        return response

    def shutdown(self):
        print("Shutting down ThumbSensor node...")


# ─────────────────────────────────────────────
#  ThumbSensor node entry point
# ─────────────────────────────────────────────
def main(args=None):
    rclpy.init(args=args)

    thumb_sensor = ThumbSensor()

    # 使用 MultiThreadedExecutor 運行節點
    executor = MultiThreadedExecutor()
    executor.add_node(thumb_sensor)

    try:
        executor.spin()
    finally:
        thumb_sensor.shutdown()
        executor.shutdown()
        thumb_sensor.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
