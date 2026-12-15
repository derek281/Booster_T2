# Stationary automatic scan

Pass `enable_auto_scan:=true` in SIM bringup and leave the cart stationary.
Call `ros2 service call /auto_scan/start std_srvs/srv/Trigger '{}'`.
The scanner verifies RGB-D and simulated yaw feedback, then sweeps the
simulated head through `viewpoints_rad`. At each step it waits for measured
settling and fresh images. RTAB-Map consumes the same camera stream.
Watch `/auto_scan/status` and call `/auto_scan/cancel` to cancel.

The current scanner uses no base motion. Separate scan image/point-cloud
archives and physical head actuation are pending.
