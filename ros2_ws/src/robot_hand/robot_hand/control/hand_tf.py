"""Thumb forward kinematics using the calibrated DH parameters."""

import numpy as np
from dm_robotics.transformations import transformations as tr

from robot_hand.calibration import hand_geometry as geometry


def dh_transform(theta, d, a, alpha):
    ct, st = np.cos(theta), np.sin(theta)
    ca, sa = np.cos(alpha), np.sin(alpha)

    return np.array(
        [
            [ct, -st * ca, st * sa, a * ct],
            [st, ct * ca, -ct * sa, a * st],
            [0.0, sa, ca, d],
            [0.0, 0.0, 0.0, 1.0],
        ]
    )


def thumb_link_poses(theta1, theta2, theta3):
    """Return the three relative link poses in ZYX order."""
    T01 = dh_transform(theta1, geometry.d1, geometry.a1, geometry.alpha1)
    T12 = dh_transform(theta2, geometry.d2, geometry.a2, geometry.alpha2)
    T23 = dh_transform(theta3, geometry.d3, geometry.a3, geometry.alpha3)

    poseular_01 = tr.hmat_to_poseuler(T01, "ZYX")
    poseular_12 = tr.hmat_to_poseuler(T12, "ZYX")
    poseular_23 = tr.hmat_to_poseuler(T23, "ZYX")
    return poseular_01, poseular_12, poseular_23
