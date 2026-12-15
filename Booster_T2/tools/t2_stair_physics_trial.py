"""Evaluate the stock T2 walking policy on corridor steps using only MuJoCo."""

import argparse
import json
import math
from pathlib import Path
from tempfile import TemporaryDirectory

import mujoco
import numpy as np
import torch

from run_t2_walk import STOP_COMMAND, T2WalkTaskCfg, WalkController
from t2_corridor_course import with_corridor_collisions
from t2_corridor_stairs import END, STANDARD_RISE, START, WIDTH, treads


def run_trial(path, rise, speed):
    config = T2WalkTaskCfg()
    config.robot.mjcf_path = str(path)
    controller = WalkController(config)
    controller.verify_model_order()
    model, data = controller.mj_model, controller.mj_data
    trunk = model.body("trunk").id
    feet = {model.geom(f"{side}_ankle_collision").id for side in ("left", "right")}
    terrain = {i for i in range(model.ngeom) if model.geom(i).name.startswith("corridor_")}
    landing_x, landing_length, landing_z = tuple(treads(rise))[4]
    force = np.zeros(6)
    max_x = float(data.qpos[0])
    max_tilt = 0.
    landing_contact = False
    upper_contact = False
    stopped_at = None
    result = "timeout"
    contact_pair = None

    controller.update_state()
    controller.start()
    try:
        while data.time < 55.:
            if data.time < 2. or stopped_at is not None:
                command = STOP_COMMAND
            else:
                rotation = data.xmat[trunk].reshape(3, 3)
                yaw = math.atan2(rotation[1, 0], rotation[0, 0])
                command = (speed, float(np.clip(-data.qpos[1], -.15, .15)),
                           float(np.clip(-2 * yaw, -.55, .55)))

            controller.vel_command.lin_vel_x, controller.vel_command.lin_vel_y, controller.vel_command.ang_vel_yaw = command
            controller.update_state()
            controller.ctrl_step(controller.policy_step())

            x, y = data.qpos[:2]
            max_x = max(max_x, float(x))
            tilt = math.degrees(math.acos(float(np.clip(data.xmat[trunk, 8], -1, 1))))
            max_tilt = max(max_tilt, tilt)
            for i, contact in enumerate(data.contact):
                first, second = int(contact.geom1), int(contact.geom2)
                if first not in terrain:
                    first, second = second, first
                if first not in terrain or second in terrain or model.geom_bodyid[second] == 0:
                    continue
                mujoco.mj_contactForce(model, data, i, force)
                if force[0] <= 20.:
                    continue
                if second not in feet:
                    contact_pair = [model.geom(first).name, model.geom(second).name]
                    result = "non_foot_contact"
                    break
                cx, _, cz = contact.pos
                landing_contact |= bool(landing_x <= cx <= landing_x + landing_length
                                        and abs(cz - landing_z) < .045)
                upper_contact |= bool(cx >= END and abs(cz) < .045)
            if contact_pair is not None:
                break
            if tilt > 45:
                result = "excessive_tilt"
                break
            if START <= x <= END and abs(y) > WIDTH / 2:
                result = "left_stair_lane"
                break
            if stopped_at is None and x >= END + .30:
                stopped_at = data.time
            if stopped_at is not None and data.time - stopped_at >= 1.5:
                result = ("complete" if landing_contact and upper_contact and x >= END + .15
                          and np.linalg.norm(data.qvel[:3]) < .15 and tilt < 15
                          else "unstable_finish")
                break
    finally:
        controller.stop()

    return {
        "rise_m": rise,
        "speed_m_s": speed,
        "result": result,
        "simulation_seconds": round(float(data.time), 3),
        "furthest_x_m": round(max_x, 3),
        "max_trunk_tilt_deg": round(max_tilt, 2),
        "landing_foot_contact": landing_contact,
        "upper_floor_foot_contact": upper_contact,
        "non_foot_contact": contact_pair,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rise", type=float, default=STANDARD_RISE)
    parser.add_argument("--speeds", type=float, nargs="+", default=[.16, .22, .30])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not (math.isfinite(args.rise) and 0 < args.rise <= STANDARD_RISE):
        parser.error("Use a rise between 0 and 0.25 m.")
    if any(not math.isfinite(speed) or not .05 <= speed <= .50 for speed in args.speeds):
        parser.error("Use speeds from 0.05 to 0.50 m/s.")
    torch.set_num_threads(1)
    with TemporaryDirectory(prefix="t2-stair-physics-") as work:
        path, _ = with_corridor_collisions(Path(work), stair_rise=args.rise)
        results = [run_trial(path, args.rise, speed) for speed in args.speeds]
    report = json.dumps(results, indent=2) + "\n"
    if args.output:
        args.output.write_text(report)
    print(report, end="")
    return 0 if all(item["result"] == "complete" for item in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
