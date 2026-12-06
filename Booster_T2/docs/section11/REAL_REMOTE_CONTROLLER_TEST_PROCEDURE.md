# Section 11 Real Remote Controller Test

## First determine the actual Booster-facing interface

    ip -br link
    ip -br addr
    ip route

Do not assume WSL eth0 is the actual robot interface.

## Run

    cd ~/robot_project/booster_t2/build

    ./booster_real_remote_controller_probe <interface> 0 20

## Check

Expected when physical hardware is available:

    matched_writers > 0
    message_count > 0
    rate_hz > 0
    message_received=1

Test:

    left stick
    right stick

    A B X Y
    LB RB LT RT
    LS RS
    Back Start

    D-pad / hat

Verify event transitions.

## No device available

These results are acceptable for development:

    return code 2
    no DDS writer

or:

    return code 3
    no controller messages

Record:

    IMPLEMENTED — TEST LATER

## Ctrl+C

Run:

    ./booster_real_remote_controller_probe <interface> 0 60

Press Ctrl+C.

The application should print its summary and close cleanly.

