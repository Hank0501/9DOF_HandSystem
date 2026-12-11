"""Poses in m and radians: x, y, z, yaw, pitch, roll (ZYX)."""

import math

import numpy as np

# palm to fanuc_flange

# Nomial transformation
# POSEULAR_FANUC_FLANGE_PALM = np.array(
#     [-0.0245, 0.09775, 0.066, math.radians(-2.092), 0.0, 0.0]
# )  # x, y, z, yaw, pitch, roll

# Nomial transformation
# POSEULAR_ADAPTER_PALM = np.array(
#     [-0.0245, 0.09775, 0.066, 0.0, 0.0, 0.0] # CAD
# )

POSEULAR_FANUC_FLANGE_PALM = np.array(
    [
        -0.0205879,
        0.0980529,
        0.0680019,
        math.radians(-2.03775),
        math.radians(0.077232),
        math.radians(0.300246),
    ]  # from calibration
)

POSEULAR_ADAPTER_ADAPTEREND = np.array(
    [
        -0.05,
        0.0,
        0.09 + 0.01,
        0.0,
        0.0,
        0.0,
    ]  # measured, old one : [-0.05, 0.0, 0.1077, 0.0, 0.0, 0.0]
)

POSEULAR_FANUC_FLANGE_ADAPTER = np.array(
    [0.0, 0.0, 0.0, math.radians(-2.092), 0.0, 0.0]  # measured
)

# Palm end for palm-fanuc_flange calibration
# --------------------------------------------------#
POSEULAR_PALM_PALMEND1 = np.array(
    [-0.015, 0.04325, 0.120, 0.0, 0.0, 0.0]  # measured
)

POSEULAR_PALM_PALMEND2 = np.array(
    [0.040, 0.04325, 0.100, 0.0, 0.0, 0.0]  # measured
)

POSEULAR_PALM_PALMEND3 = np.array([0.015, 0.0, 0.080, 0.0, 0.0, 0.0])  # measured

POSEULAR_PALM_PALMEND4 = np.array(
    [-0.015, -0.02375, 0.040, 0.0, 0.0, 0.0]  # measured
)

POSEULAR_PALM_PALMEND5 = np.array(
    [-0.045, 0.00975, 0.060, 0.0, 0.0, 0.0]  # measured
)

# thumb end for validation
# --------------------------------------------------#
POSEULAR_THUMBLINK3_THUMB_VALEND1 = np.array(
    [0.011, 0.016, 0, 0.0, 0.0, 0.0]  # measured
)

# thumb end for thumb DH calibration
# --------------------------------------------------#
POSEULAR_THUMBLINK2_THUMB_CALEND1 = np.array(
    [0.08125, 0.015, -0.005, 0.0, 0.0, 0.0]  # measured
)

POSEULAR_THUMBLINK2_THUMB_CALEND2 = np.array(
    [0.05575, 0.050, -0.020, 0.0, 0.0, 0.0]  # measured
)

POSEULAR_THUMBLINK2_THUMB_CALEND3 = np.array(
    [0.0, 0.082225, 0.020, 0.0, 0.0, 0.0]  # measured
)

POSEULAR_THUMBLINK2_THUMB_CALEND4 = np.array(
    [0.07105, -0.040, 0.01, 0.0, 0.0, 0.0]  # measured
)

# Real thumb static tf
# --------------------------------------------------#
POSEULAR_PALM_THUMBBASE = np.array(
    [0.03475, -0.0175, -0.02325, 0.0, 0.0, 1.5707963]  # measured
)
POSEULAR_THUMBLINK3_THUMBSENSOR = np.array(
    [-0.058, 0.012, 0.0, -1.5707963, -1.5707963, 0.0]  # measured
)

# Calibrated thumb DH parameters (metres, radians).
d1 = 0.0 + 0.001050705
d2 = 0.0 - 0.000931316
d3 = 0.0
a1 = 52.0 / 1000.0 - 0.000043
a2 = 80.0 / 1000.0 + 0.000831597
a3 = 80.0 / 1000.0
alpha1 = -1.0472 + 0.000848649
alpha2 = 0.0 - 0.00736498
alpha3 = 0.0
