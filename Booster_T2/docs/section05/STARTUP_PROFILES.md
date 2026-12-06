# Booster T2 Startup Profiles

## mock

Development profile.

Hardware:

OFF

Commands:

OFF

Use for:

- UI development
- logging
- diagnostics
- state machine
- ROS 2 bridge development
- autonomous software development
- unit tests

## real-readonly

STATUS:

PENDING — PHYSICAL BOOSTER T2 REQUIRED

Hardware:

ON

Commands:

OFF

Use for first physical robot integration.

Expected activities:

- DDS initialization
- connection test
- robot discovery
- IMU reading
- battery reading
- odometry reading
- joint-state reading
- fall-state reading
- remote-controller reading

No locomotion or arm command should be transmitted.

## real-command

STATUS:

PENDING — PHYSICAL BOOSTER T2 REQUIRED

Hardware:

ON

Commands:

ON

This profile must not be used until real-readonly acceptance passes.

Future prerequisites:

1. Network PASS
2. DDS PASS
3. Read-only state PASS
4. Stale detection PASS
5. Disconnect/reconnect PASS
6. Physical safety area prepared
7. Emergency stop available
8. Robot posture confirmed
9. Low-speed command procedure reviewed

Only then should command testing begin.

