# Command reference

The commands below describe a separate native/offline retargeting environment with `.booster-runtime/retarget` and a host virtual environment. Those paths are not created by the current Docker Compose image. For Docker, use the ROS underlay and overlay inside the `dev` container and install the retargeting Python dependencies before running these commands. All dataset and model paths must exist in the environment where the command runs.

## Prepare the local tools

```bash
cd "$HOME/Booster_T2"
source /opt/ros/kilted/setup.bash
source .booster-runtime/retarget/install/local_setup.bash
MODEL="$PWD/Booster_T2/assets/booster_assets/robots/T2/T2_31dof/T2_31dof.xml"
PY="$HOME/booster_t2_venv/bin/python"
export PYTHONPATH="$PWD/Booster_T2/ros2_ws/src/booster_t2_retarget${PYTHONPATH:+:$PYTHONPATH}"
```

## Process one clip or the whole local dataset

Set DATASET to the real directory on your machine. Replace CLIP with an actual BVH inside it for single-file mode. The historical Windows file list cannot substitute for these files.

```bash
DATASET="/path/to/extracted/cmu_bvh"
CLIP="/path/to/extracted/cmu_bvh/01_01.bvh"
LIB="$HOME/.local/share/booster_t2/motion_library"

"$PY" -m booster_t2_retarget.batch "$CLIP" --model "$MODEL" --output "$LIB" --mode whole
"$PY" -m booster_t2_retarget.batch "$DATASET" --model "$MODEL" --output "$LIB" --mode whole --rate 40
```

Add `--subject 01` or `--category Walking` to select a subset. Reuse the same library directory to resume. Use `--force` only to intentionally recompute. Each input appears in manifest.json. A nonzero exit means at least one selected file could not be processed or input setup was invalid.

## Play a saved library entry

Set ARTIFACT to the NPZ file listed by a successful manifest row. Set mode to the mode used by the batch command.

```bash
ARTIFACT="$LIB/replace-with-output-from-manifest.npz"
ros2 launch booster_t2_retarget bvh_retarget.launch.py \
  model_path:="$MODEL" library_path:="$ARTIFACT" mode:=whole \
  python_executable:="$PY" viewer:=true
```

Use the same launch with `bvh_path:=...` to process and preview a single original BVH interactively. Use `dataset_dir:=...` and `mode:=whole viewer:=true` to open the original dataset browser. Use only one input argument per launch. Headless playback is available with viewer false. This launch publishes visualization JointState only.

## Create, blend and inspect a new motion

Use the same MODEL and PY variables from the setup above. The sparse keyframes use radians. An omitted joint holds its last value, and the first keyframe begins from the model's default position for every omitted joint.

```bash
cat > head_turn.json <<'JSON'
{"keyframes":[
  {"time_s":0.0,"positions_rad":{"aa_head_yaw_joint":0.0}},
  {"time_s":0.3,"positions_rad":{"aa_head_yaw_joint":0.18}},
  {"time_s":0.6,"positions_rad":{"aa_head_yaw_joint":0.0}}
]}
JSON
"$PY" -m booster_t2_retarget.trajectory --model "$MODEL" --mode upper \
  author head_turn.json --output head_turn.npz
"$PY" -m booster_t2_retarget.trajectory --model "$MODEL" --mode upper \
  blend head_turn.npz head_turn.npz --transition-s 0.5 --output two_turns.npz
"$PY" -m booster_t2_retarget.trajectory --model "$MODEL" --mode upper \
  inspect two_turns.npz --passive-release-s 0.25
```

Use new destination filenames when rerunning. Set the ROS launch `library_path` to the generated NPZ and `mode:=upper` to preview it. The inspection reports observed contacts, peak finite-difference joint speed and optional unactuated release metrics. It does not measure controller tracking, fall recovery, or the response of a physical robot.
