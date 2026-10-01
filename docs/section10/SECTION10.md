# Booster T2 Section 10

## Odometry / Pose Monitoring

This section monitors Booster odometry in read-only mode.

## Official SDK type

    booster_interface::msg::Odometer

## Official SDK channel

    booster::robot::b1::kTopicOdometerState

## Verified fields

    x()
    y()
    theta()

No other odometry fields are assumed in Section 10.

## Monitoring

The application tracks:

- x
- y
- theta
- message freshness
- stale state
- disconnection
- finite values
- sample rate
- position continuity
- theta continuity
- sudden jumps

## Important

Jump thresholds in this section are development values only.

They are not Booster T2 specifications.

Physical testing will determine appropriate thresholds based on:

- actual message rate
- actual locomotion speed
- actual theta convention
- odometry reset behavior

## Read-only contract

This section creates no:

    ChannelPublisher
    LowCmd
    locomotion command
    arm command

