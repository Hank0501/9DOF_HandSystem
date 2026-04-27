import rclpy


def main(args=None):
    rclpy.init(args=args)

    hand_control = HandControl()

    rclpy.spin(hand_control)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    hand_control.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
