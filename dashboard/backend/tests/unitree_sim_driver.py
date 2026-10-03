"""Fresh-interpreter driver for the Unitree simulated command chain (Stage 19).

Run as ``python -m tests.unitree_sim_driver '<json>'`` from the backend dir.
Builds the Unitree motions path with a test guard (Unitree active, no
lifecycle refusal), forbids DDS initialization and R1Robot construction, runs
the requested motions and prints a JSON result. Separate process: importing
the real Unitree chain loads its SDK modules, which other tests must not see.
"""

from __future__ import annotations

import json
import sys

from app.models.motions import MotionMode
from app.models.robots import RobotDescriptor
from app.robots.unitree_r1 import UnitreeR1Adapter
from app.robots.unitree_r1.motions import UnitreeMotionPath
from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig
from app.robots.unitree_r1.simulation import SimulatedR1Rpc, UnitreeSimulationConfig
from app.services.errors import ApiProblem


class UnitreeActive:
    """Command guard double: Unitree R1 is active and no lifecycle refusal applies."""

    def active(self) -> RobotDescriptor:
        return UnitreeR1Adapter().descriptor

    def command_block(self, robot_id, command, kind=None):
        return None


def main(spec: dict) -> dict:
    source = str(UnitreeR1RuntimeConfig().source_dir)
    sim = UnitreeSimulationConfig(session=spec.get("session", "armed"), posture=spec.get("posture", "UNKNOWN"),
                                  scenario=spec.get("scenario", "success"))
    rpc = SimulatedR1Rpc(sim.scenario)
    path = UnitreeMotionPath(guard=UnitreeActive(), source_dir=lambda: source, simulation=sim, rpc=rpc)
    path.catalog(), path.prerequisites()
    loaded_before = sorted(m for m in sys.modules if m.split(".")[0] in ("unitree_r1", "unitree_sdk2py"))

    # Lock out DDS and R1Robot before the chain is built: any use fails loudly.
    if source not in sys.path:
        sys.path.insert(0, source)
    import unitree_r1.loco_client as loco
    import unitree_r1.robot as robot

    def forbidden(*a, **k):
        raise AssertionError("DDS initialization or R1Robot construction in the simulation")

    loco.ChannelFactoryInitialize = forbidden
    robot.R1Robot.__init__ = forbidden

    results = []
    for action, mode in spec["requests"]:
        try:
            r = path.request(action, MotionMode(mode), request_id=f"{action}-{len(results)}")
            results.append({"action": action, "state": r.state.value, "message": r.message, "accepted": r.accepted,
                            "backend": r.backend, "physical": r.physical, "events": [e.state.value for e in r.events]})
        except ApiProblem as exc:
            results.append({"action": action, "error": exc.code.value, "details": exc.details, "message": exc.message})
    return {
        "loaded_before": loaded_before,
        "results": results,
        "rpc_calls": [[name, list(args)] for name, args in rpc.calls],
        "manager_class": f"{type(path._manager).__module__}.{type(path._manager).__name__}" if path._manager else None,
        "client_class": type(path._manager.client).__name__ if path._manager else None,
        "prerequisites": [[p.name, p.ok] for p in path.prerequisites()],
        "status": path._manager.get_status() if path._manager else None,
    }


if __name__ == "__main__":
    print(json.dumps(main(json.loads(sys.argv[1])), default=str))
