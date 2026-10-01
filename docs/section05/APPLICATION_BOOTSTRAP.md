# Booster T2 Application Bootstrap

## mock

Status:

READY

Backend:

MockRobot

Hardware communication:

OFF

Commands:

OFF

This is the normal development profile while no physical Booster T2
is available.

---

## real-readonly

Status:

HARDWARE_PENDING

Backend object:

BoosterSdkRobot

DDS initialization:

NOT PERFORMED YET

Commands:

OFF

Future procedure:

1. Connect physical T2.
2. Determine network interface.
3. Populate network_interface in config.
4. Verify PC/T2 network.
5. Enable ChannelFactory initialization.
6. Start read-only DDS subscribers.
7. Validate IMU.
8. Validate battery.
9. Validate odometry.
10. Validate joints.
11. Validate fall state.
12. Validate remote controller.
13. Validate stale detection.
14. Validate disconnect/reconnect.

No locomotion commands are allowed in this stage.

---

## real-command

Status:

COMMAND_PROFILE_BLOCKED

Backend:

NOT CREATED

DDS:

NOT INITIALIZED

Commands:

NOT EXPOSED

This remains blocked until real-readonly hardware acceptance has passed.

Future unlock criteria:

- physical network PASS
- DDS discovery PASS
- read-only state PASS
- health monitoring PASS
- disconnect/reconnect PASS
- robot emergency stop available
- safe test area prepared
- high-level command API reviewed
- stand/stop procedures reviewed

