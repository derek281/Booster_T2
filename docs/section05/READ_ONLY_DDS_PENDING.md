# Booster T2 Read-Only DDS Integration

STATUS: PENDING — REAL BOOSTER T2 REQUIRED

The software-side StateStore is implemented and testable without hardware.

Future physical robot integration must populate the same StateStore.

## Intended data sources

Read-only data to validate:

- IMU
- Battery
- Odometry
- Motor/joint state
- Fall state
- Remote controller state
- Robot status/mode

## Required validation order

### 1. Network

Identify robot-facing PC interface.

Example only:

    eth0

Do not assume this value.

Verify:

    ip addr
    ip route
    ping <robot-ip>

### 2. Initialize Booster DDS

Future call:

    booster::robot::ChannelFactory::Instance()->Init(
        domain_id,
        network_interface);

Do this only when the real robot network is available.

### 3. Start read-only subscribers

Do not publish:

- LowCmd
- locomotion commands
- arm commands
- mode-change requests

Read state only.

### 4. Validate each stream

For every stream record:

- topic/channel
- message type
- receive rate
- timestamp behavior
- stale timeout
- expected ranges

### 5. Map DDS -> StateStore

DDS callback
    |
    v
Booster message
    |
    v
conversion
    |
    v
StateStore
    |
    v
application/dashboard/ROS2

### 6. Acceptance

PASS only when:

- continuous messages are received
- values change correctly
- stale data is detected
- disconnect is detected
- no actuator command is transmitted

