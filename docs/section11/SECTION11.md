# Booster T2 Section 11

## Remote Controller / Gamepad State Monitoring

Read-only DDS topic:

    rt/remote_controller_state

Message:

    booster_interface::msg::RemoteControllerState

Local SDK verified fields:

    event

    lx
    ly
    rx
    ry

    a b x y
    lb rb lt rt
    ls rs
    back start

    hat_c
    hat_u
    hat_d
    hat_l
    hat_r
    hat_lu
    hat_ld
    hat_ru
    hat_rd

    reserved

Local SDK verified event enum:

    NONE        = 0
    AXIS        = 0x600
    HAT         = 0x602
    BUTTON_DOWN = 0x603
    BUTTON_UP   = 0x604
    REMOVE      = 0x606

The local b1_api_const.hpp release does not define a
remote-controller topic constant.

The official Booster topic documentation specifies the literal:

    rt/remote_controller_state

This section creates no controller publisher and sends no motion command.

