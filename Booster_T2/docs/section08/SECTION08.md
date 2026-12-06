# Booster T2 Section 08

## Low-level state monitoring — read-only

Section 08 monitors Booster LowState without publishing commands.

## Verified SDK channel

    rt/low_state

## Verified LowState content used by this project

### IMU

    imu_state().rpy()
    imu_state().gyro()
    imu_state().acc()

### Serial motor states

    motor_state_serial()

Per-motor fields used:

    dq()
    ddq()
    tau_est()

### Parallel motor states

    motor_state_parallel()

Per-motor fields used:

    dq()
    ddq()
    tau_est()

No additional LowState field is assumed in this section.

## Important count policy

Mock motor counts are synthetic.

The real number of:

    serial motors
    parallel motors

will be measured from the physical T2.

No hard-coded physical motor count is accepted by the real monitor.

## Freshness

Development stale threshold:

    1 second

This is temporary.

After physical testing, measure the actual rt/low_state frequency and
choose a threshold based on the measured period.

## Real probe

Executable:

    booster_real_low_state_probe

Usage:

    ./booster_real_low_state_probe <interface> 0 10

Example only:

    ./booster_real_low_state_probe eth0 0 10

Do not assume eth0.

## Real acceptance

PASS requires:

- ChannelFactory initializes
- rt/low_state writer is matched
- LowState messages arrive
- message rate is measured
- IMU RPY is accessible
- IMU gyro is accessible
- IMU acceleration is accessible
- serial motor vector can be read
- parallel motor vector can be read
- dq can be read
- ddq can be read
- tau_est can be read
- Ctrl+C exits cleanly
- no ChannelPublisher exists
- no LowCmd is sent

