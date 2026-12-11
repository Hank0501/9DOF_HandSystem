from dataclasses import dataclass


@dataclass
class JointTrajectory:
    pos: list[float]  # rad
    vel: list[float]  # rad/s
    time: list[float]  # seconds
