# TO-do list

## HandControl Node
1. ~~Safely Function to Acquire Shared-variables~~
2. CAN Read Loop
3. gravity callback or 其他
4. ~~Sensor Callback~~
5. Force Timer
6. GraspObj Action
    - _grasp_goal_cb
    - _grasp_cancel_cb
    - _grasp_execute_cb
        - command_code == "grasping"的early return
        - 主流程 phase 1 : 判斷 stall_level, 決定回傳feedback與是否進到phase2
        - 主流程 phase 2 : 
        - 主流程 回傳結果 : 
7. HnadGesture Action
8. 接頭對PALM座標 使用 TF2?

## RobotHand class
1. CAN 原始讀寫
    - can_read_frame
    - can_send_frame
2. CAN Parsing and update state
    - update_from_can
    - get_finger_state
3. 控制命令, 方便call的

## GraspTask
- compute_and_send_force 不能寫死有哪些手指，應該要依據finger_list還有所有感測器資料去計算力量
- 
## GestureTask

## 整體大架構更改
- stall-level判斷
- stall-參數新增