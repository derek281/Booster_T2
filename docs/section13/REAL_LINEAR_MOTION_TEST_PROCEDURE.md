# Section 13 Real Forward / Backward Test

## Before physical execution

The robot must already be:

- powered normally
- upright
- stable
- on a level clear floor

Keep emergency-stop access available.

Clear people, cables, furniture, tools and other obstacles from
the forward and backward path.

## Network

Determine the actual Booster-facing interface:

    ip -br addr
    ip route
    ip neigh

Do not assume the interface name.

## Stage A - read-only/status test

    cd ~/robot_project/booster_t2/build

    ./booster_real_linear_motion_probe <interface> 0

This does not send a movement command.

## Stage B - physical test

Only after Stage A finds the Loco service:

    ./booster_real_linear_motion_probe <interface> 0 --execute

Sequence:

    ChangeMode(kWalking)

    Move(+0.10, 0, 0)
    wait 1 second
    Move(0, 0, 0)

    wait

    Move(-0.10, 0, 0)
    wait 1 second
    Move(0, 0, 0)

    ChangeMode(kPrepare)

Expected successful RPC result:

    0

## Hardware unavailable

If the Loco service is unavailable:

    IMPLEMENTED — TEST LATER

