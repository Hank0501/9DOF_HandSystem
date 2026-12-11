import time
from typing import Optional

from robot_hand_interfaces.action import GraspObject
from robot_hand.control.tasks import GraspingTask, ReachingTask, TaskState


def execute_reaching_phase(
    goal_handle, reaching_task: ReachingTask, *,
    hand,
    logger,
    task_update_hz,
    stall_threshold,
    get_sensor_data,
    set_sensor_data,
    set_sensor_mode,
    timeout=7.0
) -> Optional[GraspObject.Result]:
    # 檢查各手指模式
    reaching_task.check_and_set_pos_mode()
    # for finger_id in reaching_task.fingers_list:
    #     if finger.mode != FingerMode.POS:
    #         time.sleep(0.01)
    #         time.sleep(0.01)

    # 清除軌跡命令

    # 發送軌跡命令
    if not reaching_task.send_motion_traj():
        result = GraspObject.Result()
        result.error_code = GraspObject.Result.UNKNOWN
        goal_handle.abort()
        return result

    # sensor_data 清空並啟用感測器
    # 啟用感測器
    set_sensor_data(None)
    set_sensor_mode(reaching_task.command_code)

    time.sleep(2.0)  # 此等待是為了讓有效sensor資料先抓到(測試時用)

    # 同步觸發軌跡命令
    reaching_task.start_motion()
    reaching_task.set_state(TaskState.POS_MOVING)
    hand.reset_traj_done(reaching_task.fingers_list)
    time.sleep(0.5)
    # 此等待是為了避免馬上進入下面的判斷, 因為這時回傳的軌跡進度可能是舊的

    period = 1.0 / task_update_hz

    # 等待軌跡完成或取消
    t_start = time.time()
    while reaching_task.get_state() == TaskState.POS_MOVING:
        # 機器手斷線的話提早返回
        if not hand.get_hand_online():
            reaching_task.stop_motion(TaskState.FAILED)
            result = GraspObject.Result()
            result.error_code = GraspObject.Result.UNKNOWN
            goal_handle.abort()
            logger.warn(
                "Robot hand is offline. Robotic hand traj tracking disabled."
            )
            return result

        # 檢查上層是否要求取消 action
        if goal_handle.is_cancel_requested:
            # reaching_task.request_cancel()
            reaching_task.stop_motion(TaskState.CANCELLED)  # 設定機器手停止軌跡
            goal_handle.canceled()
            result = GraspObject.Result()
            result.error_code = GraspObject.Result.CANCELLED
            logger.info(
                "Reaching phase canceled. Robotic hand traj tracking disabled."
            )
            return result

        sensor = get_sensor_data()

        stall_levels = [
            hand.get_max_stall(fid) for fid in reaching_task.fingers_list
        ]
        is_stalled = any(s > stall_threshold for s in stall_levels)
        traj_done = hand.is_all_traj_done(reaching_task.fingers_list)
        timed_out = time.time() - t_start > timeout

        if sensor is not None and sensor.is_object_deteced and traj_done:
            """軌跡完成且偵測到物體"""
            logger.info("Reaching task successful")
            reaching_task.set_state(TaskState.DONE)
            return None  # 成功，繼續往 grasping phase
        elif is_stalled:
            """堵轉"""
            logger.info("Reaching task stalled")
            reaching_task.stop_motion(TaskState.FAILED)  # 設定機器手停止軌跡
            # reaching_task.set_state(TaskState.FAILED)
            result = GraspObject.Result()
            result.error_code = GraspObject.Result.STALLED
            goal_handle.abort()
            return result
        elif timed_out:
            if traj_done:
                """沒偵測到物體,軌跡完成而且時間也到了"""
                logger.info("Reaching task end while grasp is empty")
                reaching_task.set_state(TaskState.FAILED)
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.EMPTY_GRASP
                goal_handle.abort()
                return result
            else:
                """軌跡還沒完成但已經逾時"""
                logger.error("Unexpected hand motion timeout.")
                reaching_task.set_state(TaskState.FAILED)
                result = GraspObject.Result()
                result.error_code = GraspObject.Result.UNKNOWN
                goal_handle.abort()
                return result
        else:
            """正常移動中，持續等待"""
            # # 回報 feedback
            # feedback = GraspObject.Feedback()
            # feedback.stalled = False  # 可根據實際狀態調整
            # goal_handle.publish_feedback(feedback)
        time.sleep(period)


def execute_grasping_phase(
    goal_handle, grasping_task: GraspingTask, *,
    hand,
    logger,
    task_update_hz,
    force_ctrl_hz,
    get_sensor_data,
    timeout=3.0
) -> GraspObject.Result:
    # 啟用timer計算
    sensor = get_sensor_data()
    if sensor is None or not sensor.is_object_deteced:
        logger.info("Sensor data unavailable, GraspObj action aborted.")
        grasping_task.stop_grasping(TaskState.FAILED)
        result = GraspObject.Result()
        result.error_code = GraspObject.Result.GRASPING_INVALID
        goal_handle.abort()
        return result
    logger.debug("Sensor data available, starting force timer")
    grasping_task.set_force_ctrl_active(True)
    grasping_task.set_state(TaskState.FORCE_CTRLING)

    # 等待 tf2 ready
    time.sleep(2.0 * 1 / force_ctrl_hz)

    # 檢查各手指模式並切換為force
    grasping_task.check_and_set_force_mode()
    # for finger_id in grasping_task.fingers_list:
    #     if finger.mode != FingerMode.FORCE:
    #         time.sleep(0.01)
    # time.sleep(0.01)

    # 檢查5秒內感測器資料是否穩定, 抓取是否持續
    period = 1.0 / task_update_hz
    t_start = time.time()
    while time.time() - t_start < timeout:
        # ── 檢查是否已被 force timer 判定為異常（例如 joint deviation）並外部終止 ──
        # 這個檢查必須放在最前面：一旦 task 已進入 terminal state，
        # 後面的 hand_online / cancel / sensor 判斷都不再有意義
        if grasping_task.is_terminal():
            logger.warn(
                f"Grasping task terminated externally during action execution "
                f"(state={grasping_task.get_state()}), aborting action."
            )
            result = GraspObject.Result()
            result.error_code = GraspObject.Result.GRASPING_INVALID
            if goal_handle.is_active:
                goal_handle.abort()
            return result

        if not hand.get_hand_online():
            result = GraspObject.Result()
            result.error_code = GraspObject.Result.UNKNOWN
            goal_handle.abort()
            return result

        # 檢查上層是否要求取消 action
        if goal_handle.is_cancel_requested:
            grasping_task.stop_grasping(TaskState.CANCELLED)  # 先取消抓取
            # grasping_task.request_cancel()
            goal_handle.canceled()
            result = GraspObject.Result()
            result.error_code = GraspObject.Result.CANCELLED
            logger.info(
                "Grasping phase canceled. Robotic hand switch to pos mode."
            )
            return result

        # 檢查這次抓取成不成功
        # 譬如, 3秒內 sensor要一直顯示成功
        sensor = get_sensor_data()
        if sensor is None:
            logger.info(
                "Sensor data lost during grasping phase, aborting grasp."
            )
            grasping_task.stop_grasping(TaskState.FAILED)  # 停止抓取
            result = GraspObject.Result()
            result.error_code = GraspObject.Result.GRASPING_INVALID
            goal_handle.abort()
            return result

        time.sleep(period)

    # ── 返回結果（force_ctrl_active 繼續為 True）
    logger.info("Grasping task successful")
    grasping_task.set_state(TaskState.FORCE_CTRLING)
    result = GraspObject.Result()
    result.error_code = GraspObject.Result.SUCCESS
    if goal_handle.is_active:
        goal_handle.succeed()
    else:
        logger.warn("Goal is not active")
    return result
