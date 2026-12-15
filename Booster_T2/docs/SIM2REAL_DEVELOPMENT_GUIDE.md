# Sim2Real bringup

On the development checkout, source the built integration overlay:

```bash
cd "$HOME/booster_t2_merged"
source /opt/ros/kilted/setup.bash
source Booster_T2/ros2_ws/.gazebo-runtime/setup.bash
source .booster-runtime/integrated/install/local_setup.bash
export ROS_DOMAIN_ID=175 GZ_PARTITION=booster_integrated_sim
ros2 launch booster_t2_bringup full_system.launch.py mode:=SIM keyboard:=true enable_auto_scan:=true
```

Use a separate ROS domain for physical SHADOW or REAL. Launch SHADOW with
`enable_slam:=false` first to inspect actual sensor readiness without the
repeating RTAB-Map input warning. When using an already-running virtual T2,
set `start_simulator:=false joint_topic:=/booster_t2/gazebo/joint_states`
and use the walking simulator's ROS domain.

Enable optional inference with `enable_perception:=true` after sourcing the
perception overlay and its model environment. Set `enable_yolo` and
`enable_ocr` individually. This integration selects the active RGB topic
and disables the inference launch's bundled fake camera.
