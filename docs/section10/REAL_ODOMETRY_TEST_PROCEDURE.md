# Section 10 Real T2 Odometry Test Procedure

## 1. Determine robot-facing interface

    ip -br link
    ip -br addr
    ip route

Do not assume WSL eth0.

## 2. Start probe

    cd ~/robot_project/booster_t2/build

    ./booster_real_odometry_probe <interface> 0 10

Example only:

    ./booster_real_odometry_probe eth0 0 10

## 3. Check DDS matching

Expected:

    matched_writers > 0

## 4. Check traffic

Expected:

    message_count > 0
    rate_hz > 0
    message_received=1

Record the actual rate.

## 5. Stationary test

Keep robot stationary.

Observe:

    x
    y
    theta

They should normally remain approximately stable.

Do not define tolerance before measuring real behavior.

## 6. Forward displacement test

Move the robot safely using official built-in locomotion later,
after motion sections are validated.

Record start and end:

    x
    y
    theta

Determine the actual coordinate-frame convention.

Do not assume x is forward until physically verified.

## 7. Lateral displacement test

Move laterally later using official built-in motion.

Observe which coordinate changes.

Do not assume axis mapping before measurement.

## 8. Rotation test

Rotate safely in place later.

Observe:

    theta

Determine:

- sign convention
- units
- wrap behavior

Do not assume radians or degrees solely from value magnitude.
Confirm from SDK behavior/documentation and real tests.

## 9. Continuity test

Monitor:

    max_position_jump
    max_theta_jump

Normal motion should produce continuous data.

If large discontinuities occur, determine whether they are caused by:

- odometry reset
- localization reset
- service restart
- transport reconnect
- actual SDK behavior

## 10. Disconnect/reconnect

Disconnect the Booster network.

Verify messages stop.

Reconnect and rerun.

Document whether the DDS stream automatically recovers.

## 11. Ctrl+C

Run:

    ./booster_real_odometry_probe <interface> 0 60

Press Ctrl+C.

Expected:

    interrupted=1

and clean exit.

