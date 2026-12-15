"""Preview T2 stair footsteps using MuJoCo kinematics and the corridor geometry."""

from dataclasses import dataclass

import mujoco
import numpy as np
from scipy.optimize import least_squares

from t2_corridor_stairs import END, LANDING, START, STANDARD_RISE, treads


SIDES = ("left", "right")
JOINTS = ("hip_pitch", "hip_roll", "hip_yaw", "knee_pitch", "ankle_pitch", "ankle_roll")
STEP_SECONDS = 0.85
SOLE_CLEARANCE = 0.075
FOOT_TRACK = (0.115, -0.115)


def smooth(t):
    return t * t * (3 - 2 * t)


@dataclass(frozen=True)
class Step:
    foot: int
    target: tuple[float, float]
    announcement: str = ""


def course_steps():
    """Step onto every tread in sequence, with alternating steps on the landing."""
    centers = [(start + length / 2, height) for start, length, height in treads(STANDARD_RISE)]
    waypoints = [(0.28, 0.), (0.56, 0.), (0.84, 0.), (START - 0.19, 0.)]
    # Leave room for the calf beside the higher tread.
    waypoints.extend((x + .018, height) for x, height in centers[:4])
    landing_x = centers[4][0] - LANDING / 2
    landing_z = centers[4][1]
    waypoints.extend((landing_x + offset, landing_z) for offset in (.16, .44, .72, 1., 1.28, 1.56, 1.84))
    waypoints.extend((x - .018, height) for x, height in centers[5:])
    waypoints.extend(((END + 0.18, 0.), (END + 0.46, 0.), (END + 0.74, 0.)))
    for index, target in enumerate(waypoints):
        lead = index % 2
        yield Step(lead, target)
        announcement = ""
        if np.isclose(target[0], landing_x + .16):
            announcement = "25 cm preview: both feet reached the lower landing."
        elif np.isclose(target[0], END + .18):
            announcement = "25 cm preview: both feet reached the upper corridor floor."
        yield Step(1 - lead, target, announcement)


class SteepStairPreview:
    """Kinematic pose playback. No motor torques or balance dynamics are simulated."""

    def __init__(self, model, data):
        self.model = model
        self.data = data
        self.feet = np.array([[0., 0.], [0., 0.]])
        self.steps = iter(course_steps())
        self.step = next(self.steps, None)
        self.elapsed = 0.
        self.done = False
        self.legs = []
        for side in SIDES:
            ids = [model.joint(f"{side}_{name}_joint").id for name in JOINTS]
            self.legs.append((model.jnt_qposadr[ids], model.jnt_range[ids].T,
                              model.geom(f"{side}_ankle_collision").id))
            data.joint(f"{side}_shoulder_roll_joint").qpos[0] = -1.15 if side == "left" else 1.15
        self.addresses = np.concatenate([leg[0] for leg in self.legs])
        self.limits = np.concatenate([leg[1] for leg in self.legs], axis=1)
        data.qpos[self.addresses] = [-.37, 0., 0., .93, -.56, 0.] * 2
        data.qpos[2] = .93
        self.pitch = 0.
        self.set_pose(self.feet, self.feet.mean(axis=0))

    def set_pose(self, feet, center):
        model, data = self.model, self.data
        geoms = [geom for _, _, geom in self.legs]
        targets = np.column_stack((feet[:, 0], FOOT_TRACK, feet[:, 1] + .005))
        reference = np.array((center[0] - .04, center[1] + .90, 0.))
        previous = np.r_[data.qpos[[0, 2]], self.pitch, data.qpos[self.addresses]]
        lower = np.r_[center[0] - .38, center[1] + .65, -.55, self.limits[0]]
        upper = np.r_[center[0] + .38, center[1] + 1.08, .55, self.limits[1]]

        def residual(pose):
            data.qpos[[0, 2]] = pose[:2]
            data.qpos[3:7] = (np.cos(pose[2] / 2), 0., np.sin(pose[2] / 2), 0.)
            data.qpos[self.addresses] = pose[3:]
            mujoco.mj_kinematics(model, data)
            rotations = data.geom_xmat[geoms].reshape(2, 3, 3)
            soles = data.geom_xpos[geoms].copy()
            # Allow heel and toe contacts and constrain the lowest sole corner.
            soles[:, 2] -= np.sum(np.abs(rotations[:, 2, :]) * model.geom_size[geoms], axis=1)
            return np.r_[
                (soles - targets).ravel(),
                .18 * (rotations[:, :, 1] - [0., 1., 0.]).ravel(),
                .040 * rotations[:, 2, 0],
                .022 * (pose[:3] - reference),
                .007 * (pose - previous),
            ]

        starts = (previous, np.r_[reference - [.14, .03, 0.], [-.45, 0., 0., 1.0, -.55, 0.] * 2])
        for initial in starts:
            fit = least_squares(residual, np.clip(initial, lower, upper),
                                bounds=(lower, upper), max_nfev=45, gtol=1e-6)
            error = residual(fit.x)
            if np.max(np.abs(error[:6])) <= .006 and np.max(np.abs(error[6:12])) <= .020:
                break
        else:
            raise RuntimeError(f"Stair preview cannot reach foot placements {feet.tolist()}.")
        self.pitch = fit.x[2]
        mujoco.mj_forward(model, data)

    def advance(self, dt):
        self.elapsed = min(self.elapsed + dt, STEP_SECONDS)
        progress = self.elapsed / STEP_SECONDS
        swing = self.step.foot
        start = self.feet[swing]
        end = np.asarray(self.step.target)
        lift = max(start[1], end[1]) + SOLE_CLEARANCE
        feet = self.feet.copy()
        feet[swing, 0] = start[0] + smooth(float(np.clip((progress - .25) * 2, 0, 1))) * (end[0] - start[0])
        if progress < .25:
            feet[swing, 1] = start[1] + smooth(progress * 4) * (lift - start[1])
        elif progress < .75:
            feet[swing, 1] = lift
        else:
            feet[swing, 1] = lift + smooth((progress - .75) * 4) * (end[1] - lift)
        center = self.feet.mean(axis=0) + (end - start) * smooth(progress) / 2
        self.set_pose(feet, center)
        if self.elapsed >= STEP_SECONDS:
            self.feet[swing] = end
            if self.step.announcement:
                print(self.step.announcement, flush=True)
            self.step = next(self.steps, None)
            self.done = self.step is None
            self.elapsed = 0.
