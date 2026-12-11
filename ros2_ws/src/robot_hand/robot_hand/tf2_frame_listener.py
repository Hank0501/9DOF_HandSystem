#!/usr/bin/env python3
"""
tf2_frame_listener.py

用 timer 定期從 tf2 buffer 查詢指定的 target_frame -> source_frame
轉換，並印出平移量與旋轉四元數。

用法：
    ros2 run <your_package> tf2_frame_listener \
        --ros-args -p target_frame:=palm_link -p source_frame:=thumb_tip

或是直接改下面 declare_parameter 的預設值後執行。
"""

import rclpy
from rclpy.node import Node
from rclpy.duration import Duration
from rclpy.time import Time

from dm_robotics.transformations import transformations as tr
import math
import numpy as np
from tf2_ros import Buffer, TransformListener
from tf2_ros import LookupException, ConnectivityException, ExtrapolationException


class TFFrameListener(Node):
    def __init__(self):
        super().__init__('tf2_frame_listener')

        # ---- 參數：可用 -p target_frame:=... -p source_frame:=... 覆蓋 ----
        self.declare_parameter('target_frame', 'base_link')
        self.declare_parameter('source_frame', 'palm_link')
        self.declare_parameter('timer_period', 1.0)   # 秒
        # 是否用最新可用的 transform（True）還是嚴格用當下時間（False）
        self.declare_parameter('use_latest', True)

        self.target_frame = self.get_parameter('target_frame').get_parameter_value().string_value
        self.source_frame = self.get_parameter('source_frame').get_parameter_value().string_value
        timer_period = self.get_parameter('timer_period').get_parameter_value().double_value
        self.use_latest = self.get_parameter('use_latest').get_parameter_value().bool_value

        # ---- tf2 buffer / listener ----
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        # ---- timer ----
        self.timer = self.create_timer(timer_period, self.on_timer)

        self.get_logger().info(
            f'開始監聽 tf2 轉換: {self.source_frame} -> {self.target_frame} '
            f'(週期 {timer_period}s)'
        )

    def on_timer(self):
        query_time = Time() if self.use_latest else self.get_clock().now()

        try:
            # lookup_transform(target_frame, source_frame, time)
            # 回傳的 transform 代表把 source_frame 中的點轉到 target_frame
            t = self.tf_buffer.lookup_transform(
                self.target_frame,
                self.source_frame,
                query_time,
                timeout=Duration(seconds=0.1)
            )
        except LookupException as e:
            self.get_logger().warn(f'找不到 frame: {e}')
            return
        except ConnectivityException as e:
            self.get_logger().warn(f'frame tree 不連通: {e}')
            return
        except ExtrapolationException as e:
            self.get_logger().warn(f'時間外插失敗: {e}')
            return

        trans = t.transform.translation
        rot = t.transform.rotation
        quat = np.array([rot.w, rot.x, rot.y, rot.z])
        yaw, pitch, roll = tr.quat_to_euler(quat, 'ZYX')

        self.get_logger().info(
            '\n'
            f'[{self.source_frame} -> {self.target_frame}] @ '
            f'stamp={t.header.stamp.sec}.{t.header.stamp.nanosec}\n'
            f'  translation: x={trans.x:.6f}, y={trans.y:.6f}, z={trans.z:.6f}\n'
            f'  rotation(q): x={rot.x:.6f}, y={rot.y:.6f}, '
            f'z={rot.z:.6f}, w={rot.w:.6f}\n'
            f'  rotation(rpy, deg): r={math.degrees(roll):.6f}, '
            f'p={math.degrees(pitch):.6f}, y={math.degrees(yaw):.6f}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = TFFrameListener()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()