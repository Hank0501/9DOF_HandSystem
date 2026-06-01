#!/usr/bin/env python3
"""
arm_client_interactive.py
使用者輸入 a1/a2 發送 goal，等待 result 期間忽略輸入
"""

import threading
import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node

from robot_interfaces.action import GraspObject, ExecuteHandGesture


# 指令對應表：輸入字串 → (command_code, max_effort)
GRASPOBJ_COMMAND_MAP = {
    "a1": ("connector_A", 5.0),
    "a2": ("fan", 10.0),
}

GESTURE_COMMAND_MAP = {
    "b1": ("HOME"),
    "b2": ("FULLY_OPEN"),
    "b3": ("CONNECTOR_PREGRASP"),
    "b4": ("RELEASE"),
}


class ArmInteractiveClient(Node):

    def __init__(self):
        super().__init__("arm_interactive_client")
        self._grasp_action_client = ActionClient(self, GraspObject, "grasp_object")
        self._gesture_action_client = ActionClient(
            self, ExecuteHandGesture, "execute_hand_gesture"
        )

        # 等待 server，放在 __init__ 避免阻塞 callback
        self.get_logger().info("Waiting for action server...")
        self._grasp_action_client.wait_for_server()
        self._gesture_action_client.wait_for_server()
        self.get_logger().info("Server ready. Typing to send goal.")
        self.get_logger().info(f" 可用指令：{list(GRASPOBJ_COMMAND_MAP.keys())}")
        self.get_logger().info(f" 可用指令：{list(GESTURE_COMMAND_MAP.keys())}")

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
            except EOFError:
                break

            with self._busy_lock:
                if self._busy:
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
            GraspObject.Result.UNKNOWN: "UNKNOWN (3)",
            GraspObject.Result.GRASPING_INVALID: "GRASPING_INVALID (4)",
            GraspObject.Result.CANCELLED: "CANCELLED (5)",
        }

        description = error_map.get(error_code, f"UNDEFINED ERROR CODE :({error_code})")
        self.get_logger().info("=== Result of 'grasp_object' received ===")
        self.get_logger().info(f"  error_code : {error_code}")
        self.get_logger().info(f"  status     : {description}")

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
            ExecuteHandGesture.Result.COMMAND_REJECTED: "COMMAND_REJECTED (2)",
            ExecuteHandGesture.Result.CANCELLED: "CANCELLED (3)",
            ExecuteHandGesture.Result.UNKNOWN: "UNKNOWN (4)",
        }

        description = error_map.get(error_code, f"UNDEFINED ERROR CODE :({error_code})")
        self.get_logger().info("=== Result of 'execute_hand_gesture' received ===")
        self.get_logger().info(f"  error_code : {error_code}")
        self.get_logger().info(f"  status     : {description}")

        self._set_busy(False)  # ← 結果回來了，解鎖讓使用者可以繼續輸入
        print(">> ", end="", flush=True)  # 重新印出提示符


def main(args=None):
    rclpy.init(args=args)
    node = ArmInteractiveClient()

    # spin 跑在主 thread
    # input_loop 跑在獨立 thread，daemon=True 讓 Ctrl+C 可以乾淨退出
    input_thread = threading.Thread(target=node.input_loop, daemon=True)
    input_thread.start()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
