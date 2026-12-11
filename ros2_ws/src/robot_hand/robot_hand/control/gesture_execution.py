import time
from typing import Optional

from robot_hand_interfaces.action import ExecuteHandGesture
from robot_hand.control.tasks import GestureTask, TaskState


def execute_gesture_phase(
    goal_handle, gesture_task: GestureTask, *,
    hand,
    logger,
    task_update_hz,
    stall_threshold,
    timeout=15.0
) -> Optional[ExecuteHandGesture.Result]:
    gesture_task.check_and_set_pos_mode()

    # 清除軌跡命令

    # 發送軌跡命令
    if not gesture_task.send_motion_traj():
        result = ExecuteHandGesture.Result()
        result.error_code = ExecuteHandGesture.Result.UNKNOWN
        goal_handle.abort()
        return result

    # 觸發軌跡
    gesture_task.start_motion()
    gesture_task.set_state(TaskState.POS_MOVING)
    time.sleep(0.5)
    hand.reset_traj_done(gesture_task.fingers_list)

    # 等待軌跡完成
    period = 1.0 / task_update_hz

    t_start = time.time()
    while gesture_task.get_state() == TaskState.POS_MOVING:

        if not hand.get_hand_online():
            gesture_task.stop_motion(TaskState.FAILED)
            logger.warn(
                f"Robot_hand is offline, HandGesture action aborted."
            )
            result = ExecuteHandGesture.Result()
            result.error_code = ExecuteHandGesture.Result.UNKNOWN
            goal_handle.abort()
            return result

        # 檢查上層是否要求取消 action
        if goal_handle.is_cancel_requested:
            # gesture_task.request_cancel()
            gesture_task.stop_motion(TaskState.CANCELLED)  # 設定機器手停止軌跡
            goal_handle.canceled()
            result = ExecuteHandGesture.Result()
            result.error_code = ExecuteHandGesture.Result.CANCELLED
            logger.info(
                "Gesture canceled. Robotic hand traj tracking disabled."
            )
            return result

        stall_levels = [
            hand.get_max_stall(fid) for fid in gesture_task.fingers_list
        ]
        is_stalled = any(s > stall_threshold for s in stall_levels)
        traj_done = hand.is_all_traj_done(gesture_task.fingers_list)
        # print(f"traj_done: {traj_done}")

        if traj_done:
            logger.info("Gesture task successful")
            gesture_task.set_state(TaskState.DONE)
            result = ExecuteHandGesture.Result()
            result.error_code = ExecuteHandGesture.Result.SUCCESS
            if goal_handle.is_active:
                goal_handle.succeed()
            else:
                logger.warn("Goal is not active")
            return result
        elif is_stalled:
            logger.info("Gesture task stalled")
            gesture_task.stop_motion(TaskState.FAILED)  # 設定機器手停止軌跡
            gesture_task.set_state(TaskState.FAILED)
            result = ExecuteHandGesture.Result()
            result.error_code = ExecuteHandGesture.Result.STALLED
            goal_handle.abort()
            return result
        else:
            """正常移動中，持續等待"""

        time.sleep(period)
        # 逾時保護, 理論上不會發生
        if time.time() - t_start > timeout:
            logger.error("Unexpected hand motion timeout.")
            gesture_task.set_state(TaskState.FAILED)
            result = ExecuteHandGesture.Result()
            result.error_code = ExecuteHandGesture.Result.UNKNOWN
            goal_handle.abort()
            return result
