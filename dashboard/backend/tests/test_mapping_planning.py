"""The T2 mapping node's decisions without ROS: kinematics from the URDF, the robot clock, the TF plan."""

import math

import pytest

from mapping.kinematics import (
    CAMERA_LINK,
    DEFAULT_URDF,
    STAND_HEIGHT_M,
    T2Kinematics,
    Transform,
    mat_mul,
    mat_vec,
    quaternion_matrix,
    rot_x,
    rot_y,
    rpy_matrix,
)
from mapping.planning import ClockMap, imu_frame_for, plan_tf


@pytest.fixture(scope="module")
def kin() -> T2Kinematics:
    return T2Kinematics()


def close(a, b, tol=1e-3):
    return all(abs(x - y) <= tol for x, y in zip(a, b))


def test_the_project_urdf_is_the_t2():
    assert DEFAULT_URDF.is_file() and DEFAULT_URDF.name == "T2_31dof.urdf"


def test_head_camera_is_an_optical_frame_looking_35_degrees_down(kin):
    cam = kin.camera_in_body({})
    assert close(cam.translation, (0.1405, 0.0349, 0.3849))
    forward, right, down = ([cam.rotation[i][c] for i in range(3)] for c in (2, 0, 1))
    assert close(forward, (0.8206, 0.0, -0.5716)) and math.degrees(math.asin(-forward[2])) == pytest.approx(34.86, abs=0.01)
    assert close(right, (0.0, -1.0, 0.0))  # optical x = the trunk's right
    assert down[2] < -0.8  # optical y points down


def test_head_joints_turn_and_tilt_the_camera(kin):
    yawed = kin.camera_in_body({kin.head_yaw.name: 0.5})
    forward = [yawed.rotation[i][2] for i in range(3)]
    assert math.atan2(forward[1], forward[0]) == pytest.approx(0.5, abs=1e-6)
    lowered = kin.camera_in_body({kin.head_pitch.name: 0.3})
    assert -lowered.rotation[2][2] > -kin.camera_in_body({}).rotation[2][2]  # looks further down


def test_sdk_joint_layout(kin):
    q = [0.0] * 29
    q[0], q[1], q[16], q[20], q[26] = 0.1, -0.2, 0.3, 0.4, 0.5
    angles = kin.angles(q)
    assert angles["aa_head_yaw_joint"] == 0.1 and angles["head_pitch_joint"] == -0.2 and angles["waist_yaw_joint"] == 0.3
    assert angles["left_knee_pitch_joint"] == 0.4 and angles["right_knee_pitch_joint"] == 0.5
    assert kin.angles([0.0] * 23) == {}  # another layout: no names guessed
    assert "aa_head_yaw_joint" not in kin.angles([math.nan] + [0.0] * 28)


def test_trunk_height_from_the_legs(kin):
    assert kin.height({}, 0.0, 0.0) == pytest.approx(STAND_HEIGHT_M)
    crouch = {f"{s}_{j}": a for s in ("left", "right") for j, a in (("hip_pitch_joint", -0.5), ("knee_pitch_joint", 1.0))}
    assert kin.height(crouch, 0.0, 0.0) < STAND_HEIGHT_M - 0.05
    lifted = {"right_hip_pitch_joint": -0.6, "right_knee_pitch_joint": 1.2}  # one foot up: the other one stands
    assert kin.height(lifted, 0.0, 0.0) == pytest.approx(STAND_HEIGHT_M, abs=1e-6)


@pytest.mark.parametrize("roll,pitch", [(0.0, 0.0), (0.08, -0.05), (-0.1, 0.12)])
def test_ground_frame_is_gravity_aligned_under_the_trunk(kin, roll, pitch):
    ground = kin.ground({}, roll, pitch)
    tilt = mat_mul(rot_y(pitch), rot_x(roll))  # trunk in a heading-aligned world frame
    in_world = mat_mul(tilt, ground.rotation)
    assert close([in_world[i][2] for i in range(3)], (0.0, 0.0, 1.0), 1e-9)  # ground z = up
    position = mat_vec(tilt, ground.translation)
    assert close(position, (0.0, 0.0, -kin.height({}, roll, pitch)), 1e-9)  # straight below the trunk


def test_transform_algebra():
    t = Transform(rpy_matrix(0.3, -0.2, 1.1), (1.0, 2.0, 3.0))
    identity = t * t.inverse()
    assert close([v for row in identity.rotation for v in row], (1, 0, 0, 0, 1, 0, 0, 0, 1), 1e-9)
    assert close(identity.translation, (0, 0, 0), 1e-9)
    back = quaternion_matrix(*t.quaternion)
    assert close([v for row in back for v in row], [v for row in t.rotation for v in row], 1e-9)


def test_clock_map_follows_the_robot_clock():
    clock = ClockMap()
    assert clock.offset_s is None and clock.robot_time(5.0) is None and clock.mode(0.0) == "unknown"
    for i in range(50):  # robot clock 1000 s behind, 20-60 ms latency
        clock.observe(stamp_s=100.0 + i * 0.1, arrival_s=1100.0 + i * 0.1 + 0.02 + (i % 5) * 0.01)
    assert clock.offset_s == pytest.approx(1000.02, abs=0.011)
    assert clock.robot_time(1105.0) == pytest.approx(105.0 - 0.02, abs=0.011)
    assert clock.mode(wall_minus_arrival_clock=0.0) == "offset"
    assert clock.mode(wall_minus_arrival_clock=-1000.0) == "synced"  # the wall clock agrees with the robot


def test_clock_map_ignores_a_single_outlier():
    clock = ClockMap()
    for i in range(40):
        clock.observe(10.0 + i, 13.05 + i)
    clock.observe(60.0, 61.0)  # one message "2 s early" (e.g. a step of this computer's clock)
    assert clock.offset_s == pytest.approx(3.05)
    clock.observe(0.0, 50.0)  # unstamped: ignored
    assert clock.offset_s == pytest.approx(3.05)


def test_plan_without_robot_tf_publishes_the_head_chain_and_names_the_camera_frame():
    plan = plan_tf({}, "head_camera_color_optical_frame")
    assert plan.ground_parent and plan.head_joints and plan.camera_mount
    assert (plan.bridge, plan.bridge_child) == ("identity", "head_camera_color_optical_frame")
    assert plan.warnings == []


def test_plan_with_the_urdf_camera_frame_needs_no_bridge():
    plan = plan_tf({}, CAMERA_LINK)
    assert plan.head_joints and plan.camera_mount and plan.bridge is None


def test_plan_uses_the_robot_tf_when_it_places_the_camera():
    robot = {"head_yaw_link": "trunk", "head_pitch_link": "head_yaw_link", CAMERA_LINK: "head_pitch_link", "cam_optical": CAMERA_LINK}
    plan = plan_tf(robot, "cam_optical")
    assert not (plan.head_joints or plan.camera_mount or plan.bridge)
    assert plan.ground_parent and "robot's /tf places" in plan.detail


def test_plan_completes_a_partial_robot_tree():
    robot = {"head_yaw_link": "trunk", "head_pitch_link": "head_yaw_link"}  # head joints, no camera
    plan = plan_tf(robot, "cam_optical")
    assert not plan.head_joints and plan.camera_mount and plan.bridge == "identity"


def test_plan_attaches_a_camera_driver_tree_by_its_root():
    driver = {"camera_color_frame": "camera_link", "camera_color_optical_frame": "camera_color_frame"}
    plan = plan_tf(driver, "camera_color_optical_frame")
    assert (plan.bridge, plan.bridge_child) == ("invert", "camera_link")
    assert plan.warnings and "camera_link" in plan.warnings[0]


def test_plan_never_gives_the_trunk_a_second_parent():
    plan = plan_tf({"trunk": "odom", "head_yaw_link": "trunk", "head_pitch_link": "head_yaw_link"}, "cam")
    assert not plan.ground_parent
    assert any("gives the trunk a parent (odom)" in w for w in plan.warnings)


def test_imu_frame():
    assert imu_frame_for({"imu_link": "trunk"}, "imu_link") == ("imu_link", None)
    assert imu_frame_for({}, "trunk") == ("trunk", None)
    frame, warning = imu_frame_for({}, "imu")
    assert frame == "trunk" and "not on the robot's /tf" in warning
    assert imu_frame_for({}, "")[0] == "trunk"

