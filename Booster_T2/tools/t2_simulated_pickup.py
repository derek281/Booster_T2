"""Script a two-palm Revo2 pickup for the simulated corridor football."""

from xml.etree import ElementTree as ET

import mujoco
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

from t2_revo2_model import mujoco_description


BALL_MODEL = "mission_football"
SIDES = ("left", "right")
ARM_JOINTS = ("shoulder_pitch", "shoulder_roll", "elbow_pitch", "elbow_yaw",
              "wrist_pitch", "wrist_yaw", "wrist_roll")


def split_football(world):
    display = world.find("model[@name='sports_balls']/link")
    visual = display.find("visual[@name='football']")
    pose = visual.find("pose")
    model = ET.SubElement(world, "model", name=BALL_MODEL)
    ET.SubElement(model, "static").text = "true"
    origin = tuple(map(float, pose.text.split()[:3]))
    ET.SubElement(model, "pose").text = pose.text
    link = ET.SubElement(model, "link", name="ball")
    visual.remove(pose)
    display.remove(visual)
    link.append(visual)
    collision = display.find("collision[@name='football_collision']")
    display.remove(collision)
    return origin


class SimulatedPickup:
    """Render arm IK and a grasp attachment while the gait owns the base dynamics."""

    def __init__(self, controller, ball_position):
        self.model = mujoco_description().compile()
        self.data = mujoco.MjData(self.model)
        self.trunk = self.model.body("trunk").id
        self.waist = self.model.joint("waist_pitch_joint").qposadr[0]
        self.waist_pivot = self.model.body("waist_pitch_link").pos.copy()
        self.lean = 0.66
        source = controller.mj_model
        common = [source.joint(i).name for i in range(1, source.njnt)]
        self.source_qpos = [source.joint(name).qposadr[0] for name in common]
        self.target_qpos = [self.model.joint(name).qposadr[0] for name in common]
        self.arms = np.asarray([[self.model.joint(f"{side}_{name}_joint").id
                                 for name in ARM_JOINTS] for side in SIDES])
        self.addresses = self.model.jnt_qposadr[self.arms]
        self.fingers = [i for i in range(self.model.njnt) if self.model.joint(i).name not in common]
        self.hand_bodies = {self.model.jnt_bodyid[index] for index in self.fingers}
        for side in SIDES:
            for suffix in ("base_link", "wrist_roll_link", "wrist_yaw_link", "wrist_pitch_link"):
                self.hand_bodies.add(self.model.body(f"{side}_{suffix}").id)
        self.ball = np.array(ball_position, dtype=float)
        self.started = None
        self.reach = None
        self.carry = None
        self.held = False
        self.ball_offset = None
        self.source = controller.mj_data
        self.update()

    def mirrored_pose(self, lean=0.):
        trunk = self.source.body("trunk")
        self.model.body_pos[self.trunk] = trunk.xpos
        self.model.body_quat[self.trunk] = trunk.xquat
        self.data.qpos[self.target_qpos] = self.source.qpos[self.source_qpos]
        if lean:
            q = trunk.xquat
            base = Rotation.from_quat((q[1], q[2], q[3], q[0]))
            pitched = base * Rotation.from_euler("y", lean)
            x, y, z, w = pitched.as_quat()
            self.model.body_quat[self.trunk] = (w, x, y, z)
            self.model.body_pos[self.trunk] += base.apply(self.waist_pivot) - pitched.apply(self.waist_pivot)
            self.data.qpos[self.waist] -= lean

    def solve_palm(self, side, ids, addresses, target, inward):
        palm = self.data.body(f"{side}_base_link")
        initial = self.data.qpos[addresses].copy()
        lower, upper = self.model.jnt_range[ids].T

        def residual(angles):
            self.data.qpos[addresses] = angles
            mujoco.mj_forward(self.model, self.data)
            # The mounted palm's local Z points toward the interior grip.
            normal = palm.xmat.reshape(3, 3)[:, 2]
            return np.r_[palm.xpos - target, 0.055 * (normal - inward),
                         0.002 * (angles - initial)]

        solution = least_squares(residual, np.clip(initial, lower, upper), bounds=(lower, upper),
                                 max_nfev=75, ftol=1e-5)
        error = np.linalg.norm(residual(solution.x)[:3])
        return solution.x, error

    def begin(self):
        self.mirrored_pose()
        mujoco.mj_forward(self.model, self.data)
        trunk = self.source.body("trunk")
        forward = trunk.xmat.reshape(3, 3)[:, 0].copy()
        forward[2] = 0.
        forward /= np.linalg.norm(forward)
        lateral = np.array([-forward[1], forward[0], 0.])
        base_angles = self.data.qpos[self.addresses].copy()
        poses = []
        for lean, center in ((self.lean, self.ball), (0., self.ball - 0.24 * forward + [0., 0., 0.20])):
            self.mirrored_pose(lean)
            angles = []
            for side, sign, ids, addresses in zip(SIDES, (1, -1), self.arms, self.addresses, strict=True):
                target = center + sign * 0.115 * lateral - 0.17 * forward + [0., 0., 0.025]
                solution, error = self.solve_palm(side, ids, addresses, target, -sign * lateral)
                palm = self.data.body(f"{side}_base_link").xpos
                if error > 0.065 or np.linalg.norm(palm - center) > 0.255:
                    self.data.qpos[self.addresses] = base_angles
                    return False
                angles.append(solution)
            poses.append(np.asarray(angles))
        self.reach, self.carry = poses
        self.started = self.source.time
        return True

    def cancel(self):
        if not self.held:
            self.started = None

    def update(self):
        if self.started is None:
            self.mirrored_pose()
        closure = 0.
        if self.started is not None:
            elapsed = self.source.time - self.started
            reach_phase = np.clip(elapsed / 1.2, 0., 1.)
            lift_phase = np.clip((elapsed - 1.65) / 1.0, 0., 1.)
            self.mirrored_pose(self.lean * reach_phase * (1 - lift_phase))
            closure = float(np.clip((elapsed - 1.2) / 0.45, 0., 1.))
            rest = self.data.qpos[self.addresses]
            approach = (1 - reach_phase) * rest + reach_phase * self.reach
            self.data.qpos[self.addresses] = (1 - lift_phase) * approach + lift_phase * self.carry
        self.data.qpos[self.model.jnt_qposadr[self.fingers]] = closure * 0.48 * self.model.jnt_range[self.fingers, 1]
        mujoco.mj_forward(self.model, self.data)
        if self.started is not None and closure >= 1.0:
            midpoint = sum((self.data.body(f"{side}_base_link").xpos for side in SIDES)) / 2
            rotation = self.source.body("trunk").xmat.reshape(3, 3)
            if self.ball_offset is None:
                self.ball_offset = rotation.T @ (self.ball - midpoint)
            self.ball = midpoint + rotation @ self.ball_offset
            self.held = True

    def grasp_geometry_in_base(self):
        if not self.held:
            return ()
        trunk = self.source.body("trunk")
        direction = trunk.xmat.reshape(3, 3)[:2, 0].copy()
        direction /= np.linalg.norm(direction)
        lateral = np.array((-direction[1], direction[0]))
        regions = [(self.ball, 0.16)]
        regions.extend((self.data.xpos[index], 0.095) for index in self.hand_bodies)
        result = []
        for center, radius in regions:
            delta = center[:2] - trunk.xpos[:2]
            result.append((np.array((delta @ direction, delta @ lateral, center[2])), radius))
        return result

    @property
    def lifted(self):
        return self.held and self.source.time - self.started >= 2.65
