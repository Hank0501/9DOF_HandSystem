"""Gravity expressed in palm coordinates."""

import numpy as np
from dm_robotics.transformations import transformations as tr


def gravity_in_palm(rotation):
    quaternion = np.array([rotation.w, rotation.x, rotation.y, rotation.z])
    return tr.quat_rotate(quaternion, np.array([0.0, 0.0, -9.81]))
