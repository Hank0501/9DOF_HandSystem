import rclpy
from rclpy.node import Node
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from robot_interfaces.msg import ThumbSensorInfo
import math


class ThumbSensor(Node):

    def __init__(self):
        super().__init__("thumb_sensor")  # node name

        self._cb_group = ReentrantCallbackGroup()

        # ── Sensor publisher ───────────────────
        # ─────────────────────────────────────────────
        self.publisher_ = self.create_publisher(
            ThumbSensorInfo,
            "sensor_info",
            10,
            callback_group=self._cb_group,
        )

        # ── Timer ───────────────────
        # ─────────────────────────────────────────────
        timer_period = 2.0  # seconds
        self.timer = self.create_timer(
            timer_period,
            self.timer_callback,
            callback_group=self._cb_group,
        )

    def timer_callback(self):
        msg = ThumbSensorInfo()
        msg.wrench_basis = [True, True, True, True, True, True]
        msg.tf_sensc_x = 0.0
        msg.tf_sensc_y = 53.9
        msg.tf_sensc_z = 3.0
        msg.tf_sensc_roll = 0.0 * math.pi / 180.0
        msg.tf_sensc_pitch = 0.0 * math.pi / 180.0
        msg.tf_sensc_yaw = 0.0 * math.pi / 180.0
        self.publisher_.publish(msg)
        self.get_logger().info("Publishing wrench_basis")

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
