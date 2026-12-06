# Section 08 Real Booster T2 Test Procedure

## 1. Identify network interface

Run:

    ip -br link
    ip -br addr
    ip route

Identify the actual Booster-facing interface.

Do not blindly use WSL eth0.

## 2. Run for 10 seconds

    cd ~/robot_project/booster_t2/build

    ./booster_real_low_state_probe <interface> 0 10

## 3. Verify DDS discovery

Expected:

    matched_writers > 0

## 4. Verify messages

Expected:

    message_count > 0
    rate_hz > 0
    message_received=1

## 5. Record actual motor counts

Record:

    serial_motor_count
    parallel_motor_count

Do not replace these with mock counts.

## 6. Verify IMU

Confirm plausible:

    imu.rpy
    imu.gyro
    imu.acc

When stationary:

- gyro should normally be near zero
- acceleration should include gravity according to sensor orientation

Do not hard-code orientation assumptions before physical validation.

## 7. Verify motor data

Check first serial and/or parallel motor:

    dq
    ddq
    tau_est

Later extend logging to every motor if required.

## 8. Ctrl+C test

Run:

    ./booster_real_low_state_probe <interface> 0 60

Press Ctrl+C.

Expected:

- clean result summary
- interrupted=1
- reader closes
- process exits normally

## 9. Network disconnect

While monitoring:

- disconnect Booster network
- verify message count stops increasing
- note behavior
- reconnect network
- rerun monitor
- verify recovery

## 10. Tune freshness threshold

Measure real rate.

Example concept:

    period = 1 / rate_hz

Then choose a stale threshold with suitable margin.

Do not assume 1 second is the final threshold.

