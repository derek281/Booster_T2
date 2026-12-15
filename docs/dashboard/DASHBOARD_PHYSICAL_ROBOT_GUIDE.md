# Physical Booster T2 monitoring guide

1. On Windows and WSL2, verify the machine can reach the robot Ethernet subnet through the intended adapter. Check IP addresses and route selection. On the Jetson, verify the actual architecture and Ubuntu release before using an offline package bundle.
2. In a ROS terminal on the workstation or Jetson, source the intended Kilted underlay and a matching overlay. Check project package prefix and that ROS discovery sees actual firmware/native-adapter nodes. Check real low state, camera, IMU, odometry and TF samples. Firmware topics must be discovered rather than assumed.
3. On the computer serving the dashboard, start the read-only profile. This command loads an installed ROS environment and creates the existing observation node. It does not start SDK actions or a teleop publisher.

```bash
cd "$HOME/booster_t2_merged"
ROS_DOMAIN_ID=0 bash Booster_T2/dashboard/scripts/start_dashboard.sh --ros
```

Replace 0 with the numeric ROS domain observed on the target graph. If the overlay lives elsewhere, set BOOSTER_ROS_INSTALL to its install directory. Open the dashboard from the same computer. Compare Sensors and camera freshness with CLI samples and measure timestamp alignment. Verify RTAB-Map and perception in isolation before simultaneous operation. Navigation shows the physical map and read-only exploration state where configured. The simulated navigation panel is unavailable in this profile.

SDK compatibility and supervised movement are separate acceptance steps. The --ros-control profile is for an independently commissioned bridge profile and leaves node launch and physical authorization to that verified setup. No physical compatibility assertion follows from launching it.

[Complete guide](BOOSTER_T2_COMPLETE_DASHBOARD_GUIDE.md)
