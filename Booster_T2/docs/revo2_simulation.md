# BrainCo Revo2 simulation preview

This is a **native simulation procedure** requiring a local Gazebo runtime, Python environment, and downloaded datasets. Those `.booster-runtime` and `$HOME/booster_t2_venv` paths are not supplied by the current Compose service. For the current Docker build and ROS package commands, use [the Docker guide](../../docker/BUILD_AND_RUN_GUIDE.md).


The previews attach the left and right Revo2 URDFs to the T2 wrist-roll links
and replace the stock hand meshes. The combined model has 53 articulated
joints. The wrist mounts are provisional simulation transforms.

## Preview the hands in Gazebo

From the repository root, run the corridor's standing-model preview.

```bash
source Booster_T2/ros2_ws/.gazebo-runtime/setup.bash
python3 Booster_T2/tools/run_t2_gazebo_preview.py --revo2
```

This Gazebo view displays the articulated hand models in their neutral pose.

## Fit and play the supplied hand dataset in MuJoCo

The vendor LeRobot example contains one 553-frame episode at 30 Hz. The fitter
selects its twelve named finger commands, reconstructs the held-out frames
by interpolation, and records the fitted clip and within-episode error.
The MuJoCo preview also applies the URDF's ten finger couplings. Unitree arm
commands are outside this hand-only clip.

```bash
runtime="$PWD/.booster-runtime"
python3 -m pip install --target "$runtime/revo2-python" duckdb
dataset="$PWD/Booster_T2/sdk/brainco_revo2/source/unitree-g1-brainco-hand/datasets_example/lerobot_datasets_v3.0/unitree_only_head_camera_test24"

PYTHONPATH="$runtime/revo2-python" "$HOME/booster_t2_venv/bin/python" \
  Booster_T2/tools/t2_revo2_motion.py \
  "$dataset" "$runtime/revo2/recorded-hand-motion.npz" --viewer
```

The fit is a reconstruction baseline for this demonstration. A policy that
reacts to new observations needs multiple task demonstrations and independent
test episodes.

## Play a Unitree Pick Apple episode

The public [Pick Apple dataset](https://huggingface.co/datasets/unitreerobotics/G1_Brainco_PickApple_Dataset)
uses Unitree channel names. The preview maps Thumb to flexion, ThumbAux to
rotation, and the other four channels to their proximal finger joints.
For the downloaded sample, use `--normalized` to map the 0–1 commands to
the simulator's joint limits.

```bash
runtime="$PWD/.booster-runtime"
dataset="$runtime/revo2/pick-apple"
PYTHONPATH="$runtime/revo2-python" "$HOME/booster_t2_venv/bin/python" \
  Booster_T2/tools/t2_revo2_motion.py "$dataset" "$dataset/episode-0.npz" \
  --episode 0 --normalized --viewer
```

Change both occurrences of `0` to preview episode 1 or 2.
