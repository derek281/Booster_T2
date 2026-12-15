#!/usr/bin/env bash
set -eo pipefail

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
fi

source /opt/ros/kilted/setup.bash
export PYTHONPATH="$deploy:$workspace/Booster_T2/assets/booster_assets/src${PYTHONPATH:+:$PYTHONPATH}"
if ! "$python" -c 'import mujoco' >/dev/null 2>&1 && [[ -x "$mujoco_python" ]]; then
    mujoco_site="$("$mujoco_python" -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
    export PYTHONPATH="$mujoco_site:$PYTHONPATH"
fi

if [[ "${1:-}" == --stair-physics-trial ]]; then
    shift
    exec "$python" "$workspace/Booster_T2/tools/t2_stair_physics_trial.py" "$@"
fi

if [[ "${1:-}" == --gazebo ]]; then
    shift
    gazebo_runtime="$workspace/Booster_T2/ros2_ws/.gazebo-runtime"
    if [[ -f "$gazebo_runtime/setup.bash" ]]; then
        source "$gazebo_runtime/setup.bash"
    fi
    gazebo_clicks=false
    headless=false
    for argument in "$@"; do
        case "$argument" in
            --click-to-walk) gazebo_clicks=true ;;
            --headless) headless=true ;;
        esac
    done
    if $gazebo_clicks && ! $headless; then
        plugin_source="$workspace/Booster_T2/tools/gazebo_walk_goal"
        plugin_build="$workspace/.booster-runtime/gazebo-walk-goal"
        if (
            # The extracted Gazebo packages keep their development files under this root.
            cmake_args=()
            if [[ -d "$gazebo_runtime/root" ]]; then
                root="$gazebo_runtime/root"
                multiarch="$(gcc -print-multiarch)"
                lib="$root/usr/lib/$multiarch"
                prefixes="$(printf '%s;' "$root"/opt/ros/kilted/opt/* /opt/ros/kilted/opt/* "$root/usr")"
                export PKG_CONFIG_PATH="$lib/pkgconfig:$root/usr/share/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}"
                export LIBRARY_PATH="$lib${LIBRARY_PATH:+:$LIBRARY_PATH}"
                cmake_args+=("-DCMAKE_PREFIX_PATH=$prefixes")
                if [[ -d "$lib/cmake/Qt5QuickControls2" ]]; then
                    cmake_args+=("-DQt5QuickControls2_DIR=$lib/cmake/Qt5QuickControls2")
                fi
                if [[ -e "$lib/libprotobuf.so" ]]; then
                    cmake_args+=("-DProtobuf_INCLUDE_DIR=$root/usr/include" "-DProtobuf_LIBRARY=$lib/libprotobuf.so")
                elif [[ -L "$lib/libprotobuf.so" ]]; then
                    protobuf="$(readlink "$lib/libprotobuf.so")"
                    cmake_args+=("-DProtobuf_INCLUDE_DIR=$root/usr/include" "-DProtobuf_LIBRARY=/usr/lib/$multiarch/$protobuf")
                fi
            fi
            cmake -S "$plugin_source" -B "$plugin_build" "${cmake_args[@]}" &&
                cmake --build "$plugin_build" -j2
        ); then
            export GZ_GUI_PLUGIN_PATH="$plugin_build${GZ_GUI_PLUGIN_PATH:+:$GZ_GUI_PLUGIN_PATH}"
            export BOOSTER_GAZEBO_WALK_GOAL=1
        else
            printf 'Gazebo click plugin could not build. Use 2D Goal Pose in RViz2.\n' >&2
        fi
    fi
    transport="$(ros2 pkg prefix gz_transport_vendor)/opt/gz_transport_vendor/lib/python"
    messages="$(ros2 pkg prefix gz_msgs_vendor)/opt/gz_msgs_vendor/lib/python"
    export PYTHONPATH="$transport:$messages:$gazebo_runtime/root/usr/lib/python3/dist-packages:$PYTHONPATH"
    exec "$python" "$workspace/Booster_T2/tools/run_t2_gazebo_walk.py" "$@"
fi

exec "$python" "$workspace/Booster_T2/tools/run_t2_walk.py" "$@"
