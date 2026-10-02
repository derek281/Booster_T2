# Booster T2 Section 17

## Locomotion Command Safety / Supervisory Gating

This section implements an APPLICATION-LEVEL locomotion supervisor.

It is not:

- a custom gait controller
- a custom balance controller
- a replacement for Booster built-in safety
- a low-level motor controller
- a WBC/MPC/ZMP implementation

The supervisor gates calls to:

    B1LocoClient::Move(vx, vy, vyaw)

Checks:

    hardware enabled
    commands enabled
    explicit execution authorization
    operator deadman active
    Loco service available
    state fresh
    robot mode query valid
    robot in kWalking
    finite command values
    application component limits
    valid command duration

Application development limits:

    |vx|   <= 1.50 m/s
    |vy|   <= 0.50 m/s
    |vyaw| <= 1.00 rad/s

(Raised on 2026-10-02 from 0.25 / 0.25 / 0.50; pinned by tests/test_speed_limits.cpp.)
    duration <= 3000 ms

These are NOT declared Booster T2 hardware limits.

All physical test commands are time-bounded.

A zero command is sent after the command interval:

    Move(0, 0, 0)

