# Bash and Linux for this project

Bash resolves paths, selects an interpreter, exports configuration and starts processes. A new terminal starts its own shell context. source changes values in the current shell; child processes inherit exported values.

## Worked example

Quoting a workspace path with a space keeps it as one argument. Command substitution captures stdout. The quoted argument vector preserves argument boundaries. exec replaces the shell process.

## Read the implementation

[run_t2_walk.sh](../../Booster_T2/tools/run_t2_walk.sh) · lines 4–15 in the inspected worktree.

```bash
workspace="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
deploy="${BOOSTER_T2_DEPLOY_DIR:-$workspace/.booster-runtime/booster_deploy}"
python="${BOOSTER_T2_WALK_PYTHON:-$HOME/booster_t2_yolo_venv/bin/python}"
mujoco_python="${BOOSTER_T2_MUJOCO_PYTHON:-$HOME/booster_t2_venv/bin/python}"

if [[ ! -s "$deploy/tasks/locomotion/robots/t2/models/t2_walk.pt" ]]; then
    printf 'Booster Deploy or the T2 walk policy is missing at %s. See Booster_T2/docs/mujoco_walking.md.\n' "$deploy" >&2
    exit 1
fi
if [[ ! -x "$python" ]]; then
    printf 'Python with PyTorch is missing at %s. Set BOOSTER_T2_WALK_PYTHON or see Booster_T2/docs/mujoco_walking.md.\n' "$python" >&2
    exit 1
```

```mermaid
flowchart LR
  N0["Terminal working directory"]
  N1["Resolve script location"]
  N2["Source underlay and runtime"]
  N3["Select Gazebo or MuJoCo launcher"]
  N0 --> N1 --> N2 --> N3
```

## Inspect it

Use `pwd` to verify the working directory, `type -a ros2 python3` to see command resolution, and `bash -n Booster_T2/tools/run_t2_walk.sh` to check syntax without running the launcher. `uname -m` identifies the kernel architecture.
