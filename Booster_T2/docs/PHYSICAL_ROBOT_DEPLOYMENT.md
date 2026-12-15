# Physical deployment

1. Prepare compatible offline artifacts using the [ARM64 installation guide](physical_t2_onboard.md)
   and [offline bundle guide](physical_t2_offline.md).
2. Review the [native interfaces](BOOSTER_T2_NATIVE_INTERFACES.md) and run
   read-only discovery. Verify the robot's ROS and SDK networks independently.
3. Start SHADOW with SLAM disabled and identify the real camera feeds, TF,
   robot status and joint order.
4. Enable passive mapping and check the saved map while an operator drives.
5. Complete the [physical commissioning procedure](physical_t2.md) before
   trying supported SDK locomotion or gated exploration.

Software tests and physical deployment evidence are tracked separately.
