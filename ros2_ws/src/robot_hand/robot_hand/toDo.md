# TO-do list

## HandControl Node
1. ~~Safely Function to Acquire Shared-variables~~
2. CAN Read Loop
3. gravity callback or 其他
4. Sensor Callback
    - ~~把施密特trigger拿掉，這應該在thumb_sensor node實現~~
5. Force Timer
    - ~~計算並發送力量命令若出問題要主動讓機器手進入位控並讓state為FAILED~~
    - ~~抓取期間若感測器為none也要讓機器手進入位控並讓state為FAILED~~
6. GraspObj Action
    - _grasp_goal_cb
    - _grasp_cancel_cb
    - _grasp_execute_cb 
    - _execute_reaching_phase
        - 寫入軌跡時依該要先清除軌跡佇列內容比較安全?
        - service 啟用感測器
        - ~~等待軌跡完成時若goal cancel，要記得主動disable機棄手軌跡追蹤~~
    - _execute_grasping_phase
        - ~~等待時若goal cancel，要記得主動停止機器手力控~~
        - ~~等待時若夾取失敗，切換機器手成位控~~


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