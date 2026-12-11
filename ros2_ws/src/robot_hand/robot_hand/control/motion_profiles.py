import math

from robot_hand.hardware.hand_driver import FingerID, JointID
from robot_hand.control.trajectory import JointTrajectory

# 夾取動作對應的目標角度表（依實際填入）
# 巢狀字典
REACHING_MOTION_TABLE: dict[str, dict[FingerID, dict[JointID, JointTrajectory]]] = {
    "CONNECTOR_A": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(91.0)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(58.098-2 +8)],  # 6+5是為了reaching可以預接觸
                pos=[1.027 + math.radians(3), 1.027 + math.radians(8)],
                vel=[0.0, 0.0],
                time=[2.0, 2.5],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(-11.9519-1.0)],  # -1是為了reaching可以預接觸
                pos=[-0.225, -0.225],
                vel=[0.0, 0.0],
                time=[2.0, 3.0],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(30)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[1.098, 1.098],
                vel=[0.0, 0.0],
                time=[2.0, 3.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.293, 0.293],
                vel=[0.0, 0.0],
                time=[2.0, 3.0],
            ),
        },
    },
    "FAN": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.85378],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(58.098-2 +8)],  # 6+5是為了reaching可以預接觸
                pos=[1.10667, 1.10667+math.radians(1)],
                vel=[0.0, 0.0],
                time=[2.0, 3.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(-11.9519-1.0)],  # -1是為了reaching可以預接觸
                pos=[-0.1733],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[-0.16567],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[0.63507+math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.82835-math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                # pos=[0.07976, 0.07976-math.radians(5)],
                pos=[0.16414-math.radians(2), 0.16414-math.radians(3)],
                vel=[0.0, 0.0],
                time=[2.0, 3.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[0.50161, 0.50161+math.radians(1)],
                vel=[0.0, 0.0],
                time=[2.0, 3.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.86823],
                vel=[0.0],
                time=[2.0],
            ),
        },
    }
}

GESTURE_MOTION_TABLE: dict[str, dict[FingerID, dict[JointID, JointTrajectory]]] = {
    "FULLY_OPEN": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(-30.0)],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(30.0)],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
        },
    },
    "HOME": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
        },
    },
    "CONNECTOR_PREGRASP": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(91.0)],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(53.858-2)],
                pos=[1.025 - math.radians(10)],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(-13.1)],
                pos=[-0.233],
                vel=[0.0],
                time=[0.8],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                pos=[0.0],
                vel=[0.0],
                time=[0.8],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(30.36)],  # math.radians(30.36)
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(52.082)], # math.radians(52.082)
                pos=[1.112 - math.radians(10)],
                vel=[0.0],
                time=[0.8],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(17.5)], # math.radians(17.5)
                pos=[0.3],
                vel=[0.0],
                time=[0.8],
            ),
        },
    },
    # 適用於風扇靜止時抓取
    "FAN_PREGRASP_ALL": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.85378 - math.radians(4)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(58.098-2 +8)],  # 6+5是為了reaching可以預接觸
                pos=[1.10667],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(-11.9519-1.0)],  # -1是為了reaching可以預接觸
                pos=[-0.1733],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[-0.16567],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[0.63507+math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.82835-math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                # pos=[0.07976, 0.07976-math.radians(5)],
                pos=[0.16414],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[0.50161-math.radians(2.2)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.86823+math.radians(2.2)],
                vel=[0.0],
                time=[2.0],
            ),
        },
    },
    # 僅Ind 和 Mid 優先至定位
    "FAN_PREGRASP_I_M": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(30)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(58.098-2 +8)],  # 6+5是為了reaching可以預接觸
                pos=[0.0],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(-11.9519-1.0)],  # -1是為了reaching可以預接觸
                pos=[math.radians(45)],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[-0.16567],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[0.63507+math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.82835-math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                # pos=[0.07976, 0.07976-math.radians(5)],
                pos=[0.16414-math.radians(2)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[0.50161],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.86823],
                vel=[0.0],
                time=[2.0],
            ),
        },
    },
    # 僅Ind 和 Thu 優先至定位
    "FAN_PREGRASP_T_I": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[0.85378],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(58.098-2 +8)],  # 6+5是為了reaching可以預接觸
                pos=[1.10667],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(-11.9519-1.0)],  # -1是為了reaching可以預接觸
                pos=[-0.1733],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.INDEX: {
            JointID.JOINT1: JointTrajectory(
                pos=[-0.16567],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[0.63507+math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[0.82835-math.radians(1)],
                vel=[0.0],
                time=[2.0],
            ),
        },
        FingerID.MIDDLE: {
            JointID.JOINT1: JointTrajectory(
                # pos=[0.07976, 0.07976-math.radians(5)],
                pos=[math.radians(15)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT2: JointTrajectory(
                # pos=[math.radians(61.87+2+8)],  # 78.266
                pos=[math.radians(10)],
                vel=[0.0],
                time=[2.0],
            ),
            JointID.JOINT3: JointTrajectory(
                # pos=[math.radians(18.8+1.0)],  # -4
                pos=[math.radians(80)],
                vel=[0.0],
                time=[2.0],
            ),
        },
    },
    "THUMB_CMC_0": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(0)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
    "THUMB_CMC_30": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(30)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
    "THUMB_CMC_60": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(60)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
    "THUMB_CMC_90": {
        FingerID.THUMB: {
            JointID.JOINT1: JointTrajectory(
                pos=[math.radians(90)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
    "THUMB_MCP_0": {
        FingerID.THUMB: {
            JointID.JOINT2: JointTrajectory(
                pos=[math.radians(0)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
    "THUMB_MCP_25": {
        FingerID.THUMB: {
            JointID.JOINT2: JointTrajectory(
                pos=[math.radians(25)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
    "THUMB_MCP_50": {
        FingerID.THUMB: {
            JointID.JOINT2: JointTrajectory(
                pos=[math.radians(50)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
    "THUMB_MCP_75": {
        FingerID.THUMB: {
            JointID.JOINT2: JointTrajectory(
                pos=[math.radians(75)],
                vel=[0.0],
                time=[0.8],
            )
        }
    },
}
