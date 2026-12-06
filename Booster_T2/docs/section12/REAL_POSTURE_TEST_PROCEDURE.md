# Section 12 Physical T2 Posture Test

## Important

GetUp physically moves the entire robot.

Before using --execute:

1. Verify the Booster T2 is powered normally.
2. Verify emergency stop operation.
3. Clear people, cables, tools and obstacles around the robot.
4. Put the robot in a safe location with enough clearance.
5. Make sure the robot is not on a table or unstable surface.
6. Use only the Booster built-in high-level controller.
7. Keep access to emergency stop.

## Determine Booster-facing interface

    ip -br link
    ip -br addr
    ip route

Do not assume WSL eth0 is the actual Booster interface.

## Stage A - read-only real probe

    cd ~/robot_project/booster_t2/build

    ./booster_real_posture_probe <interface> 0

This sends no posture command.

Expected when robot is available:

    [PASS] B1LocoClient service available

If unavailable:

    [REAL TEST NOT READY] B1LocoClient service unavailable

This is TEST LATER if the physical T2 is absent.

## Stage B - physical execution

ONLY when robot and test area are ready:

    ./booster_real_posture_probe <interface> 0 --execute

Execution sequence:

    ChangeMode(kPrepare)

    GetMode / GetStatus

    GetUp()

    GetMode / GetStatus

## Expected

Prepare:

    prepare_rpc_code=0

GetUp:

    get_up_rpc_code=0

The final status should be inspected.

Do not assume final mode/body-control values until measured
on the actual T2 firmware.

