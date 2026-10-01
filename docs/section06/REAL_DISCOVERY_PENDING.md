# Booster T2 Real SDK Initialization and Discovery

STATUS:

PENDING — PHYSICAL BOOSTER T2 REQUIRED

The software discovery architecture is implemented.

Real DDS discovery must not be marked PASS until the physical robot is
available.

---

# Phase 1 — Physical preparation

1. Power on the Booster T2.

2. Keep the robot in a safe non-command development state.

3. Do not start locomotion tests.

4. Do not publish LowCmd.

5. Do not initialize arm-control publishers.

6. Connect the development PC to the Booster robot network.

Possible connection methods depend on the final T2 configuration.

Do not assume an IP address.

---

# Phase 2 — Identify PC interface

Run:

    ip -br addr

Run:

    ip route

Determine the interface connected to the Booster network.

Examples could look like:

    eth0
    eth1
    enx...

Do not hard-code an interface before checking the actual machine.

Store the final value in:

    config/booster_profiles.conf

under:

    [real-readonly]

Example only:

    network_interface=eth1

---

# Phase 3 — Verify network

Determine the T2 IP/subnet from official configuration or actual robot
network information.

Verify:

    ip addr show <interface>

Verify routes:

    ip route

If the robot IP is known:

    ping <robot-ip>

Record:

- PC address
- robot address
- subnet
- interface
- gateway if any
- multicast behavior

---

# Phase 4 — DDS initialization

Only after networking is correct, enable the following code path in
BoosterDiscovery:

    booster::robot::ChannelFactory::Instance()->Init(
        options.domain_id,
        options.network_interface);

The local inspected Booster SDK accepts:

    domain_id

and

    network_interface

for ChannelFactory initialization.

Start with the same domain used by Booster's official examples unless
the deployed T2 documentation specifies otherwise.

---

# Phase 5 — Read-only discovery

After ChannelFactory initialization:

1. Initialize only read/query APIs.

2. Do not publish locomotion commands.

3. Do not publish arm commands.

4. Query any official robot/device information API available in the
   installed SDK.

5. Determine actual available identity fields.

Possible application fields are:

- robot_name
- model
- serial_number
- software_version
- SDK-compatible version
- address

IMPORTANT:

Do not invent values for fields the SDK does not provide.

Unsupported values remain empty.

---

# Phase 6 — Verify model

The target must be identified as Booster T2 through an official SDK or
device-information result if that information is exposed.

Do not infer the model solely from IP address.

Record the exact SDK response.

---

# Phase 7 — DDS/service verification

Verify the services required by the project are reachable.

Start only with read-only paths.

Verify later:

- robot/device info
- robot status
- IMU
- battery
- odometry
- motor/joint state
- fall state
- remote-controller state

Do not test commands in Section 06.

---

# Phase 8 — Timeout behavior

Test:

1. robot ON
2. discovery works
3. disconnect robot network
4. discovery returns NOT_FOUND/TIMEOUT/ERROR as appropriate
5. reconnect network
6. discovery recovers

Document actual timing.

Replace mock timeout assumptions with measured real values.

---

# Phase 9 — Discovery acceptance criteria

Section 06 real hardware portion is PASS only when:

- correct network interface identified
- ChannelFactory initializes
- DDS communication starts
- physical T2 is discovered
- model identity is verified if exposed
- read-only service communication works
- discovery timeout works
- network loss is detected
- network reconnect works
- no actuator command is transmitted

---

# Forbidden during Section 06

Do not:

- walk the robot
- stand/sit through SDK commands
- move arms
- move grippers/hands
- publish LowCmd
- use custom motion control
- enable real-command profile

Those belong to later sections.

