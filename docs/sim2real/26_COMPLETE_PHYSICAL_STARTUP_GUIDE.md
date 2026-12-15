# Physical startup sequence

1. Confirm machine identity, installed target overlay and offline bundle manifest.
2. Keep the robot under the manufacturer's approved passive procedure and confirm stop authority with site supervision.
3. Verify Ethernet and ROS/SDK discovery with independent passive observers. Record official firmware, source name/type and transform chain.
4. Start SHADOW with SLAM disabled to verify robot feedback. Add stationary physical SLAM only after camera/TF synchronization is measured. Check `/rtabmap/map` and `/rtabmap/cloud_map`.
5. Inspect route-only and observation status before considering any bridge that permits execution. Use the [approved deployment checklist](../physical_robot_troubleshooting/20_FINAL_DEPLOYMENT_CHECKLIST.md).

The current integrated REAL launch does not execute retarget motions or authorize vendor locomotion. Use the ROS observation command reference for read-only steps. Hardware-specific execution commands are outside this manual until commissioned.
