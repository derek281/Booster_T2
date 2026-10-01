# Booster T2 Section 06 Real Hardware Test

This procedure is fully defined now.

Execution will occur later when the physical Booster T2 is available.

## 06-08 — ChannelFactory initialization

1. Power on Booster T2.

2. Connect development PC to the Booster network.

3. Determine the robot-facing PC interface:

    ip -br link
    ip -br addr
    ip route

4. Confirm the interface is UP.

5. Run the read-only probe:

    ./booster_real_readonly_probe <interface> 0 10

Example only:

    ./booster_real_readonly_probe eth0 0 10

Do not assume eth0.

The program calls:

    ChannelFactory::Instance()->Init(
        domain_id,
        network_interface);

## 06-09 — Physical robot discovery

Discovery is considered successful only when:

- DDS has at least one matching writer
- LowState messages are received
- LowState data is structurally valid

ChannelFactory initialization alone does not equal robot discovery.

## 06-10 — DDS verification

The probe validates:

### LowState

Topic:

    rt/low_state

Checks:

- writer matched
- message count
- measured rate
- IMU data accessible
- serial motor state vector accessible
- parallel motor state vector accessible

### BatteryState

Topic:

    rt/battery_state

Checks:

- writer matched
- message count
- measured rate
- voltage accessible
- current accessible
- SOC accessible
- average voltage accessible

### Odometer

Topic source:

    booster::robot::b1::kTopicOdometerState

Checks:

- writer matched
- message count
- measured rate
- x accessible
- y accessible
- theta accessible

## 06-11 — Acceptance criteria

PASS requires:

- ChannelFactory initialized on correct interface
- at least one Booster DDS writer detected
- LowState received
- valid LowState data
- commands disabled
- no ChannelPublisher created
- no LowCmd transmitted
- no locomotion command transmitted
- no arm command transmitted

Battery and odometry should also be validated and documented.

If either is absent, investigate the deployed T2 software configuration
before marking those individual streams PASS.

## Network-loss test

After initial PASS:

1. Start the probe.
2. Confirm messages arrive.
3. Disconnect the robot network.
4. Verify message counters stop increasing.
5. Reconnect the network.
6. Re-run the probe if necessary.
7. Confirm DDS communication returns.

Record whether automatic reconnection works without process restart.

## Rate measurement

The program reports:

    low_state.rate_hz
    battery.rate_hz
    odometry.rate_hz

Do not assume these rates beforehand.

Use measured rates to tune stale-data thresholds in the project
HealthMonitor.

