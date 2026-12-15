# Command reference

In the workstation workspace, resolve packages and inspect launch flags:

```bash
source /opt/ros/kilted/setup.bash
ros2 pkg prefix booster_t2_sim2real
ros2 pkg executables booster_t2_sim2real
ros2 launch booster_t2_bringup full_system.launch.py --show-args
```

Inspect a running **approved passive or simulator graph**:

```bash
ros2 node info /sim2real_motion_capture
ros2 topic list -t
ros2 topic info -v /joint_states
ros2 topic echo --once /sim2real/motion_status
ros2 service list -t
ros2 action list -t
```

After starting the isolated SIM launch, these services only control local capture and preview:

```bash
ros2 service call /sim2real/start_recording std_srvs/srv/Trigger '{}'
ros2 service call /sim2real/save_recording std_srvs/srv/Trigger '{}'
ros2 param set /sim2real_motion_capture preview_file /absolute/path/to/recording.json
ros2 service call /sim2real/preview std_srvs/srv/Trigger '{}'
ros2 service call /sim2real/cancel std_srvs/srv/Trigger '{}'
```

Sourcing selects the installation. Inspect commands report paths, graph identities and state. The service and parameter commands modify the running simulator recorder or save a recording, and were not used during this audit. Do not use a physical command publisher as a fixture.
