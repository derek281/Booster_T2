"""Decisions of the T2 mapping node that need no ROS (unit-tested in tests/test_mapping_planning.py).

* ``ClockMap``: ``/low_state`` has no header, so its IMU and joint angles are
  stamped from their arrival time in the robot's clock, estimated from the
  camera's stamps (the robot and this computer may not share a clock).
* ``plan_tf``: the robot may publish its own ``/tf``. Only what is missing to
  connect the camera's frame to the trunk is published, never a second parent
  for a frame the robot already places.
* ``imu_frame_for``: the frame the IMU is relayed in.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field
from typing import Mapping, Optional

from mapping.kinematics import BODY_LINK, CAMERA_LINK, HEAD_PITCH_LINK

# Clocks closer than this are taken as the same clock (NTP-synchronised robot and computer).
SYNC_TOLERANCE_S = 0.25


class ClockMap:
    """Robot time of a local arrival time, from (stamp, arrival) pairs of a stamped robot topic.

    Arrivals are on this computer's monotonic clock: its wall clock can step (WSL corrects
    its clock by ~0.5 s steps), the monotonic clock never does. ``arrival - stamp`` is
    the clock difference plus the transport latency; a low percentile over a recent
    window estimates it (the minimum would keep a single outlier for the whole window).
    """

    PERCENTILE = 0.1

    def __init__(self, window: int = 60, tolerance_s: float = SYNC_TOLERANCE_S) -> None:
        self._diffs: deque[float] = deque(maxlen=window)
        self._tolerance = tolerance_s

    def observe(self, stamp_s: float, arrival_s: float) -> None:
        if stamp_s > 0.0:
            self._diffs.append(arrival_s - stamp_s)

    @property
    def offset_s(self) -> Optional[float]:
        """Arrival clock minus robot clock (latency included); None before the first stamp."""
        if not self._diffs:
            return None
        ordered = sorted(self._diffs)
        return ordered[int(self.PERCENTILE * (len(ordered) - 1))]

    def robot_time(self, arrival_s: float) -> Optional[float]:
        offset = self.offset_s
        return None if offset is None else arrival_s - offset

    def wall_offset_s(self, wall_minus_arrival_clock: float) -> Optional[float]:
        """This computer's wall clock minus the robot's clock (latency included)."""
        offset = self.offset_s
        return None if offset is None else offset + wall_minus_arrival_clock

    def mode(self, wall_minus_arrival_clock: float) -> str:
        """"synced" when the robot's clock agrees with this computer's wall clock, else "offset"."""
        offset = self.wall_offset_s(wall_minus_arrival_clock)
        if offset is None:
            return "unknown"
        return "synced" if abs(offset) < self._tolerance else "offset"


def ancestors(parents: Mapping[str, str], frame: str) -> list[str]:
    """``frame``'s parents up to the root of its tree (cycles stop the walk)."""
    out: list[str] = []
    seen = {frame}
    while frame in parents:
        frame = parents[frame]
        if frame in seen:
            break
        out.append(frame)
        seen.add(frame)
    return out


def connected(parents: Mapping[str, str], frame: str, body: str) -> bool:
    return frame == body or body in ancestors(parents, frame)


@dataclass
class TfPlan:
    """What the mapping node publishes so that RTAB-Map finds ground -> trunk -> camera."""

    camera_frame: str
    # The ground frame is the trunk's parent (ground <- trunk), so the odometry can be published as
    # odom <- ground: only when the robot's /tf gives the trunk no parent. Otherwise it is a leaf
    # (trunk <- ground) and RTAB-Map reads the odometry from its topic alone.
    ground_parent: bool = True
    # trunk <- head_yaw_link <- head_pitch_link from the head joint angles.
    head_joints: bool = False
    # head_pitch_link <- head_booster_stereo_rgb_link (the URDF's fixed camera mount).
    camera_mount: bool = False
    # head_booster_stereo_rgb_link <- the camera's own frame: "identity" (the image's frame is the
    # URDF camera frame under another name) or "invert" (the image frame hangs under its own root,
    # e.g. a camera driver's camera_link: the root is placed so that the image frame lands on the mount).
    bridge: Optional[str] = None
    bridge_child: Optional[str] = None
    detail: str = ""
    warnings: list[str] = field(default_factory=list)


def plan_tf(parents: Mapping[str, str], camera_frame: str, body: str = BODY_LINK) -> TfPlan:
    """``parents``: child -> parent of every transform other nodes (the robot) publish."""
    plan = TfPlan(camera_frame=camera_frame, ground_parent=body not in parents)
    if not plan.ground_parent:
        plan.warnings.append(f"The robot's /tf gives the {body} a parent ({parents[body]}): the ground frame hangs under the "
                             f"{body} and the visual odometry is not published as TF")
    if connected(parents, camera_frame, body):
        plan.detail = f"The robot's /tf places the camera frame {camera_frame} on the {body}"
        return plan
    plan.head_joints = not connected(parents, HEAD_PITCH_LINK, body)
    plan.camera_mount = not connected(parents, CAMERA_LINK, body)
    if camera_frame == CAMERA_LINK:
        pass
    elif camera_frame not in parents:
        plan.bridge, plan.bridge_child = "identity", camera_frame
    else:
        root = ancestors(parents, camera_frame)[-1]
        plan.bridge, plan.bridge_child = "invert", root
        plan.warnings.append(f"Camera frame {camera_frame} hangs under {root}, which is not on the {body}: "
                             f"{root} is placed so that {camera_frame} lands on the URDF head camera mount")
    published = [what for what, on in (("head joints from /low_state", plan.head_joints),
                                       ("the URDF head camera mount", plan.camera_mount)) if on]
    if plan.bridge == "identity":
        published.append(f"{camera_frame} as the URDF camera frame")
    plan.detail = "Published: " + ", ".join(published) if published else "Nothing missing"
    return plan


def imu_frame_for(parents: Mapping[str, str], imu_frame: str, body: str = BODY_LINK) -> tuple[str, Optional[str]]:
    """The frame the robot's IMU messages are relayed in, and a warning when it had to be assumed.

    The T2's IMU sits at the trunk origin, aligned with it (MuJoCo model, ``<site name="imu">``);
    an IMU frame that the robot's /tf does not connect to the trunk is taken as the trunk.
    """
    if not imu_frame:
        return body, f"The robot's IMU messages have no frame: taken as the {body}"
    if connected(parents, imu_frame, body):
        return imu_frame, None
    return body, f"IMU frame {imu_frame} is not on the robot's /tf: taken as the {body} (the T2's IMU is at the trunk origin)"
