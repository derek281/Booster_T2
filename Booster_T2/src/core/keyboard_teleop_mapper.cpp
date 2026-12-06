#include "booster_t2/keyboard_teleop_mapper.hpp"

#include <cctype>

namespace booster_t2 {

KeyboardTeleopMapper::KeyboardTeleopMapper(
    KeyboardTeleopConfig config)
    : config_(config)
{
}

const KeyboardTeleopConfig&
KeyboardTeleopMapper::config() const
{
    return config_;
}

KeyboardTeleopEvent
KeyboardTeleopMapper::map(
    char key) const
{
    KeyboardTeleopEvent event;

    event.key = key;

    event.command.duration_ms =
        config_.command_duration_ms;

    if (key == 27)
    {
        event.action =
            KeyboardTeleopAction::QUIT;

        event.stop_requested = true;
        event.quit_requested = true;

        event.reason =
            "ESC requested teleop shutdown";

        return event;
    }

    if (key == ' ')
    {
        event.action =
            KeyboardTeleopAction::STOP;

        event.stop_requested = true;

        event.reason =
            "SPACE requested zero velocity";

        return event;
    }

    const char normalized =
        static_cast<char>(
            std::tolower(
                static_cast<unsigned char>(key)));

    switch (normalized)
    {
        case 'w':
        {
            event.action =
                KeyboardTeleopAction::MOVE;

            event.command.vx_mps =
                config_.forward_speed_mps;

            event.reason =
                "Forward";

            break;
        }

        case 's':
        {
            event.action =
                KeyboardTeleopAction::MOVE;

            event.command.vx_mps =
                -config_.forward_speed_mps;

            event.reason =
                "Backward";

            break;
        }

        case 'a':
        {
            event.action =
                KeyboardTeleopAction::MOVE;

            event.command.vy_mps =
                config_.lateral_speed_mps;

            event.reason =
                "Left";

            break;
        }

        case 'd':
        {
            event.action =
                KeyboardTeleopAction::MOVE;

            event.command.vy_mps =
                -config_.lateral_speed_mps;

            event.reason =
                "Right";

            break;
        }

        case 'q':
        {
            event.action =
                KeyboardTeleopAction::MOVE;

            event.command.vyaw_rad_s =
                config_.yaw_rate_rad_s;

            event.reason =
                "Yaw left / positive yaw";

            break;
        }

        case 'e':
        {
            event.action =
                KeyboardTeleopAction::MOVE;

            event.command.vyaw_rad_s =
                -config_.yaw_rate_rad_s;

            event.reason =
                "Yaw right / negative yaw";

            break;
        }

        case 'x':
        {
            event.action =
                KeyboardTeleopAction::QUIT;

            event.stop_requested = true;
            event.quit_requested = true;

            event.reason =
                "X requested teleop shutdown";

            break;
        }

        default:
        {
            event.action =
                KeyboardTeleopAction::INVALID;

            event.reason =
                "Unmapped keyboard input";

            break;
        }
    }

    return event;
}

}  // namespace booster_t2
