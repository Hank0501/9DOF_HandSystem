#!/usr/bin/env python3
"""
arm_client_interactive.py
使用者輸入 a1/a2 發送 goal，等待 result 期間忽略輸入
"""

import threading
import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node

from robot_hand_interfaces.action import GraspObject, ExecuteHandGesture
from robot_hand_interfaces.msg import CheckHand

import math
import time
from rclpy.executors import MultiThreadedExecutor
from rclpy.callback_groups import ReentrantCallbackGroup
import tf2_ros
from tf2_ros import StaticTransformBroadcaster
from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener
from geometry_msgs.msg import TransformStamped
import numpy as np
from dm_robotics.transformations import transformations as tr

# 指令對應表：輸入字串 → (command_code, max_effort)
GRASPOBJ_COMMAND_MAP = {
    "a1": ("CONNECTOR_A", 4.0),
    "a2": ("FAN", 3.0),
}

GESTURE_COMMAND_MAP = {
    "b0": ("RELEASE"),
    "b1": ("HOME"),
    "b2": ("FULLY_OPEN"),
    "b3": ("CONNECTOR_PREGRASP"),
    "b4": ("FAN_PREGRASP_ALL"),
    "b5": ("FAN_PREGRASP_T_I"),
    "b6": ("FAN_PREGRASP_I_M"),

    "b_t_cmc0":("THUMB_CMC_0"),
    "b_t_cmc30":("THUMB_CMC_30"),
    "b_t_cmc60":("THUMB_CMC_60"),
    "b_t_cmc90":("THUMB_CMC_90"),
    "b_t_mcp0":("THUMB_MCP_0"),
    "b_t_mcp25":("THUMB_MCP_25"),
    "b_t_mcp50":("THUMB_MCP_50"),
    "b_t_mcp75":("THUMB_MCP_75"),
}


class ArmInteractiveClient(Node):

    # 手臂J6法蘭面 至 手臂基座的轉換
    POSEULER_WBASE_FANUC_FLANGE = np.array(
        [0.0, 0.0, 0.0, 0.0, 0.0, math.radians(90)]
    )  # x, y, z, yaw, pitch, roll

    def __init__(self):
        super().__init__("arm_interactive_client")

        self._cb_group = ReentrantCallbackGroup()

        # ── Action Client ────────────────────────
        # ─────────────────────────────────────────────
        self._grasp_action_client = ActionClient(
            self, GraspObject, "grasp_object", callback_group=self._cb_group
        )
        self._gesture_action_client = ActionClient(
            self,
            ExecuteHandGesture,
            "execute_hand_gesture",
            callback_group=self._cb_group,
        )

        # 等待 server，放在 __init__ 避免阻塞 callback
        self.get_logger().info("Waiting for action server...")
        self._grasp_action_client.wait_for_server()
        self._gesture_action_client.wait_for_server()
        self.get_logger().info("Server ready. Typing to send goal.")
        self.get_logger().info(f" 可用指令：{list(GRASPOBJ_COMMAND_MAP.keys())}")
        self.get_logger().info(f" 可用指令：{list(GESTURE_COMMAND_MAP.keys())}")

        # ── tf2 ────────────────────────
        # ─────────────────────────────────────────────
        self._static_broadcaster = StaticTransformBroadcaster(self)
        # self._publish_static_transforms()

        self._tf_buffer = Buffer()
        self._tf_listener = TransformListener(self._tf_buffer, self)

        # ── CheckHand Subscription ────────────────────────
        # ─────────────────────────────────────────────
        self.create_subscription(
            CheckHand,
            "check_hand",
            self._check_hand_cb,
            10,
            callback_group=self._cb_group,
        )
        self._latest_check_hand = None
        self._check_hand_lock = threading.Lock()

        # True 表示正在等待 result，此時忽略輸入
        self._busy = False
        self._busy_lock = threading.Lock()

    # ------------------------------------------------------------------ #
    #  輸入迴圈（跑在獨立 thread）
    # ------------------------------------------------------------------ #
    def input_loop(self):
        while rclpy.ok():
            try:
                user_input = input(">> ").strip().lower()
                print(repr(user_input))
                # print(f"busy : {self._getbusy()}")
            except EOFError:
                break

            if self._getbusy():
                print("[忙碌中] 等待上一個 goal 完成，請稍後再試")
                continue

            if (
                user_input not in GRASPOBJ_COMMAND_MAP
                and user_input not in GESTURE_COMMAND_MAP
            ):
                print(f"[未知指令] : {user_input}")
                print("...")
                print("...")
                print(f" 可用指令：{list(GRASPOBJ_COMMAND_MAP.keys())}")
                print(f" 可用指令：{list(GESTURE_COMMAND_MAP.keys())}")
                continue

            if user_input.startswith("a"):
                command_code, max_effort = GRASPOBJ_COMMAND_MAP[user_input]
                self._set_busy(True)
                self._send_grasp_object(command_code, max_effort)
            elif user_input.startswith("b"):
                target_pose_name = GESTURE_COMMAND_MAP[user_input]
                self._set_busy(True)
                self._send_hand_gesture(target_pose_name)

    # ------------------------------------------------------------------ #
    #  安全設置 _busy flag
    # ------------------------------------------------------------------ #

    def _set_busy(self, value: bool):
        with self._busy_lock:
            self._busy = value
        # time.sleep(1.0)

    def _getbusy(self):
        with self._busy_lock:
            return self._busy

    # ------------------------------------------------------------------ #
    #  GraspObject Action 發送流程
    # ------------------------------------------------------------------ #

    def _send_grasp_object(self, command_code: str, max_effort: float):
        goal_msg = GraspObject.Goal()
        goal_msg.command_code = command_code
        goal_msg.max_effort = max_effort

        self.get_logger().info(
            f'Sending "grasp_object", goal : command_code="{command_code}", max_effort={max_effort}'
        )
        future = self._grasp_action_client.send_goal_async(goal_msg)
        future.add_done_callback(self._grasp_obj_goalResp_cb)

    def _grasp_obj_goalResp_cb(self, future):
        goal_handle = future.result()
        print(f"goal_handle accept : {goal_handle.accepted}")
        if not goal_handle.accepted:
            self.get_logger().warn(" Goal of'grasp_object' rejected by server")
            self._set_busy(False)  # 釋放，讓使用者可以再試
            return

        self.get_logger().info("Goal of'grasp_object' accepted, waiting for result...")
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self._grasp_obj_get_result_cb)

    def _grasp_obj_get_result_cb(self, future):
        result = future.result().result
        error_code = result.error_code

        error_map = {
            GraspObject.Result.SUCCESS: "SUCCESS (0)",
            GraspObject.Result.STALLED: "STALLED (1)",
            GraspObject.Result.EMPTY_GRASP: "EMPTY_GRASP (2)",
            GraspObject.Result.GRASPING_INVALID: "GRASPING_INVALID (3)",
            GraspObject.Result.CANCELLED: "CANCELLED (4)",
            GraspObject.Result.UNKNOWN: "UNKNOWN (5)",
        }

        description = error_map.get(error_code, f"UNDEFINED ERROR CODE :({error_code})")
        self.get_logger().info("=== Result of 'grasp_object' received ===")
        self.get_logger().info(f"  error_code : {error_code}")
        self.get_logger().info(f"  status     : {description}")

        self._print_grasped_object_tf()
        self._wait_and_print_check_hand()

        self._set_busy(False)  # ← 結果回來了，解鎖讓使用者可以繼續輸入
        print(">> ", end="", flush=True)  # 重新印出提示符

    # ------------------------------------------------------------------ #
    #  ExecuteHandGesture Action 發送流程
    # ------------------------------------------------------------------ #

    def _send_hand_gesture(self, target_pose_name: str):
        """"""
        goal_msg = ExecuteHandGesture.Goal()
        goal_msg.target_pose_name = target_pose_name
        self.get_logger().info(
            f'Sending "execute_hand_gesture", goal : target_pose_name="{target_pose_name}"'
        )
        future = self._gesture_action_client.send_goal_async(goal_msg)
        future.add_done_callback(self._hand_gest_goalResp_cb)

    def _hand_gest_goalResp_cb(self, future):
        """"""
        goal_handle = future.result()
        print(f"goal_handle accept : {goal_handle.accepted}")
        if not goal_handle.accepted:
            self.get_logger().warn(" Goal of'execute_hand_gesture' rejected by server")
            self._set_busy(False)  # 釋放，讓使用者可以再試
            return

        self.get_logger().info(
            "Goal of'execute_hand_gesture' accepted, waiting for result..."
        )
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self._hand_gest_get_result_cb)

    def _hand_gest_get_result_cb(self, future):
        """"""
        result = future.result().result
        error_code = result.error_code

        error_map = {
            ExecuteHandGesture.Result.SUCCESS: "SUCCESS (0)",
            ExecuteHandGesture.Result.STALLED: "STALLED (1)",
            ExecuteHandGesture.Result.CANCELLED: "CANCELLED (2)",
            ExecuteHandGesture.Result.UNKNOWN: "UNKNOWN (3)",
        }

        description = error_map.get(error_code, f"UNDEFINED ERROR CODE :({error_code})")
        self.get_logger().info("=== Result of 'execute_hand_gesture' received ===")
        self.get_logger().info(f"  error_code : {error_code}")
        self.get_logger().info(f"  status     : {description}")

        self._wait_and_print_check_hand()

        self._set_busy(False)  # ← 結果回來了，解鎖讓使用者可以繼續輸入
        print(">> ", end="", flush=True)  # 重新印出提示符

    # ------------------------------------------------------------------ #
    #  CheckHand callback
    # ------------------------------------------------------------------ #
    def _check_hand_cb(self, msg: CheckHand):
        with self._check_hand_lock:
            self._latest_check_hand = msg

    # ------------------------------------------------------------------ #
    #  Other func.
    # ------------------------------------------------------------------ #
    def _publish_static_transforms(self):
        T = tr.poseuler_to_hmat(self.POSEULER_WBASE_FANUC_FLANGE, "ZYX")
        pos, quat = tr.hmat_to_pos_quat(T)
        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = "wbase"
        t.child_frame_id = "fanuc_flange"
        t.transform.translation.x = pos[0] / 1000
        t.transform.translation.y = pos[1] / 1000
        t.transform.translation.z = pos[2] / 1000
        t.transform.rotation.w = quat[0]
        t.transform.rotation.x = quat[1]
        t.transform.rotation.y = quat[2]
        t.transform.rotation.z = quat[3]
        self._static_broadcaster.sendTransform(t)

    def _print_grasped_object_tf(self):
        try:
            transform = self._tf_buffer.lookup_transform(
                "wbase", "grasped_object", rclpy.time.Time()
            )
            tx = transform.transform.translation.x
            ty = transform.transform.translation.y
            tz = transform.transform.translation.z
            rx = transform.transform.rotation.x
            ry = transform.transform.rotation.y
            rz = transform.transform.rotation.z
            rw = transform.transform.rotation.w
            self.get_logger().info("=== grasped_object → wbase TF ===")
            self.get_logger().info(
                f"  translation : x={tx:.4f}, y={ty:.4f}, z={tz:.4f}"
            )
            self.get_logger().info(
                f"  rotation(q) : x={rx:.4f}, y={ry:.4f}, z={rz:.4f}, w={rw:.4f}"
            )
        except Exception as e:
            self.get_logger().warn(f"lookup_transform 失敗: {e}")

    def _wait_and_print_check_hand(self, wait_sec: float = 0.0):
        time.sleep(wait_sec)
        STATE_MAP = {
            CheckHand.NONE: "NONE",
            CheckHand.RUNNING: "RUNNING",
            CheckHand.DONE: "DONE",
            CheckHand.FAILED: "FAILED",
            CheckHand.CANCELLED: "CANCELLED",
            CheckHand.UNKNOWN: "UNKNOWN",
        }
        with self._check_hand_lock:
            msg = self._latest_check_hand
        if msg is None:
            self.get_logger().warn("CheckHand: 尚未收到任何訊息")
        else:
            self.get_logger().info("=== CheckHand 狀態 ===")
            self.get_logger().info(f"  is_online : {msg.is_online}")
            self.get_logger().info(
                f"  reaching  : {STATE_MAP.get(msg.reaching, msg.reaching)}"
            )
            self.get_logger().info(
                f"  grasping  : {STATE_MAP.get(msg.grasping, msg.grasping)}"
            )
            self.get_logger().info(
                f"  gesture   : {STATE_MAP.get(msg.gesture, msg.gesture)}"
            )


def main(args=None):
    rclpy.init(args=args)

    arm_client = ArmInteractiveClient()
    executor = MultiThreadedExecutor()
    executor.add_node(arm_client)

    # spin 跑在主 thread
    # input_loop 跑在獨立 thread，daemon=True 讓 Ctrl+C 可以乾淨退出
    input_thread = threading.Thread(target=arm_client.input_loop, daemon=True)
    input_thread.start()

    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        executor.shutdown()
        arm_client.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
