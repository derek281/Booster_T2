# Booster T2 Hardware-Dependent Validation

STATUS: PENDING

Reason:
A physical Booster T2 is not currently available.

The following tests must NOT be considered validated until the real robot
is available.

## PENDING-01 Physical network connection

1. Power on Booster T2 according to Booster documentation.
2. Connect the development PC to the robot network.
3. Determine the robot-side network interface.
4. Determine the robot IP address.
5. Determine the PC IP address.
6. Confirm both are on the correct subnet.
7. Verify basic network reachability.
8. Verify firewall rules.
9. Verify DDS multicast/unicast traffic.
10. Record final interface and IP configuration.

PASS criteria:
- PC can communicate with robot network.
- Correct SDK network interface is identified.
- DDS discovery works.

## PENDING-02 Read-only SDK communication

Do not send locomotion or arm commands yet.

1. Initialize the Booster SDK.
2. Use the correct network interface.
3. Start read-only subscribers.
4. Read robot status.
5. Read IMU.
6. Read battery status.
7. Read odometry.
8. Read joint/motor state.
9. Read remote-controller state if available.
10. Verify update rate and timestamps.

PASS criteria:
- Valid robot messages received continuously.
- No actuator commands transmitted.

## PENDING-03 High-level command validation

Only after PENDING-01 and PENDING-02 pass.

1. Establish a clear test area.
2. Use physical emergency-stop capability.
3. Start from supported safe robot posture.
4. Validate mode switching.
5. Validate stand command.
6. Validate zero-velocity command.
7. Validate very-low-speed forward motion.
8. Stop.
9. Validate backward motion.
10. Validate lateral motion.
11. Validate turning.
12. Validate combined motion.

PASS criteria:
- Every command returns expected status.
- Robot remains stable.
- Stop command works reliably.

## PENDING-04 Arm validation

1. Verify sufficient free workspace around robot.
2. Identify arm joint ordering.
3. Read actual arm state.
4. Test one arm at a time.
5. Use small motions first.
6. Verify joint limits.
7. Test dual-arm interface only after single-arm validation.

## PENDING-05 End-effector validation

Hardware dependent.

Possible configurations:
- no end effector
- YS gripper
- JZ gripper
- Revo2Hand
- WujiHand

Identify the physical robot configuration before selecting APIs or models.

