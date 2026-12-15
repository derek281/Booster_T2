# Troubleshooting RGB-D input

The pasted RTAB-Map warnings reported no synchronized input for five seconds.
The node listed its subscriptions, but the log did not identify which
publishers were available or whether their clocks and QoS matched. The
hardware-only launcher without a robot has no camera source.

Use integrated SIM when the physical T2 is unavailable. For physical
diagnosis, launch SHADOW with `enable_slam:=false` and check:

```bash
ros2 topic echo /booster/common/diagnostics
bash Booster_T2/tools/inspect_booster_t2_interfaces.sh \
  /boostercamera/head/rgb /boostercamera/head/depth /boostercamera/head/rgb/camera_info
```

The monitor distinguishes absent publishers, absent samples, stopped streams
and invalid payloads. Once all three streams are present, check timestamp
alignment, the camera's calibrated TF and the active ROS domain. Queue tuning
only helps when compatible publishers deliver messages.

## RViz shows Global Status Error after integrated startup

Check the RTAB-Map process output before changing the RViz fixed frame. If
SQLite reports that the database path is a directory, RTAB-Map exits and RViz
cannot receive `map` or `/rtabmap/cloud_map`. Rebuild the SLAM overlay with
the corrected launch. An omitted or empty database argument now selects a
new database under `ROS_HOME` (normally `~/.ros`). An explicit path must
name a database file. Restart the integrated launch after rebuilding.
