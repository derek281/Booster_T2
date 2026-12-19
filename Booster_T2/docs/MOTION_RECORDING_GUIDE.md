# Capture and preview simulated motion

For the current Docker setup, start [integrated SIM bringup](SIM2REAL_DEVELOPMENT_GUIDE.md) first. Run the service commands below in another `dev` container shell after sourcing `/opt/ros/kilted/setup.bash` and `/workspace/Booster_T2/ros2_ws/install/local_setup.bash`. Save recordings under `/workspace/Booster_T2/data/` to persist them on the host.


Run integrated SIM bringup and manipulate the simulated head or connect the
recorder to the running walking simulator. These Trigger services start and
save the sampled joint feedback:

```bash
ros2 service call /sim2real/start_recording std_srvs/srv/Trigger '{}'
ros2 service call /sim2real/save_recording std_srvs/srv/Trigger '{}'
```

Saving returns a file in `motion_directory`. Set the absolute file path with
`ros2 param set /sim2real_motion_capture preview_file /path/to/motion.json`,
then call `/sim2real/preview` with the same service type. The node publishes
on a dedicated preview topic. `/sim2real/cancel` cancels recording or playback.

The file stores observed position and available velocity, joint order,
source timestamps, robot model, and frame. Validation covers schema,
finite values, joint names and timing. SHADOW additionally checks live joint
ordering and freshness, and reports the maximum position difference during playback. This file has no actuator authorization, vendor
joint mapping, commanded positions, or mechanically commissioned limits.
