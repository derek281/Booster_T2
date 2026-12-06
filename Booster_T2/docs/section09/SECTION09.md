# Booster T2 Section 09

## IMU Monitoring and Validation

Section 09 extracts and validates IMU information from Booster LowState.

## Source

DDS topic:

    rt/low_state

Message:

    booster_interface::msg::LowState

IMU object:

    low_state->imu_state()

Verified fields:

    rpy()
    gyro()
    acc()

## Read-only contract

This section creates only:

    ChannelSubscriber<LowState>

It does not create:

    ChannelPublisher
    LowCmd
    locomotion commands
    arm commands
    hand commands

## Development validation

Checks include:

- connection state
- validity
- freshness
- stale detection
- finite RPY
- finite gyro
- finite acceleration
- gyro norm
- acceleration norm
- broad development plausibility limits

The broad limits are not Booster specifications.

They must be tuned later using real T2 measurements.

## Physical acceptance

The real probe must confirm:

- rt/low_state writer matched
- messages received
- update rate measured
- RPY readable
- gyro readable
- acceleration readable
- all values finite
- Ctrl+C clean shutdown
- no publishers created

