#include "booster_t2/gamepad_teleop.hpp"

namespace booster_t2 {

const char*
gamepadTeleopStatusToString(
    GamepadTeleopStatus status)
{
    switch (status)
    {
        case GamepadTeleopStatus::IDLE:
            return "IDLE";

        case GamepadTeleopStatus::MOTION_REQUEST:
            return "MOTION_REQUEST";

        case GamepadTeleopStatus::STOP_REQUEST:
            return "STOP_REQUEST";

        case GamepadTeleopStatus::INVALID_INPUT:
            return "INVALID_INPUT";

        case GamepadTeleopStatus::DISCONNECTED:
            return "DISCONNECTED";

        case GamepadTeleopStatus::READ_ERROR:
            return "READ_ERROR";

        case GamepadTeleopStatus::BLOCKED_SUPERVISOR:
            return "BLOCKED_SUPERVISOR";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
