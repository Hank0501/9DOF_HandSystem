"""Poses in mm and radians: x, y, z, yaw, pitch, roll (ZYX)."""

import math

import numpy as np

# 用於無感測器時的理論轉換, poseuler = [x, y, z, yaw, pitch, roll] in ZYX order, in mm and rad
POSEULER_CONNECTOR_SRthu_Cthu = np.array([0.0, 54.0, 3.0, 0.0, 0.0, 0.0])
POSEULER_CONNECTOR_OBJ_Cthu = np.array([0.0, -3.0, -1.25, 0.0, math.pi, 0.0])
POSEULER_CONNECTOR_Cthu_Cmid = np.array([0.0, 0.0, 2.5, 0.0, math.pi, 0.0])

POSEULER_FAN_SRthu_Cthu = np.array([0.0, 56.0, 3.0, 0.0, 0.0, 0.0])
POSEULER_FAN_OBJ_Cthu = np.array([-25.0 - 17.0, -25.0 + 38.0, 0.0, math.radians(-95.0), 0.0, math.radians(-90.0)])
POSEULER_FAN_OBJ_Cind = np.array([-25.0 + 15.0, 25.0 + 12.0, 0.0, math.radians(180.0), 0.0, math.radians(-90.0)])
POSEULER_FAN_OBJ_Cmid = np.array([25.0 + 11.5, 25.0 - 19.0, 0.0, math.radians(90.0), 0.0, math.radians(-90.0)])

CONNECTOR_LENGTH = 14  # mm
