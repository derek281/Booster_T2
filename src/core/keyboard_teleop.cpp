#include "booster_t2/keyboard_teleop.hpp"

namespace booster_t2 {

const char*
keyboardTeleopActionToString(
    KeyboardTeleopAction action)
{
    switch (action)
    {
        case KeyboardTeleopAction::INVALID:
            return "INVALID";

        case KeyboardTeleopAction::MOVE:
            return "MOVE";

        case KeyboardTeleopAction::STOP:
            return "STOP";

        case KeyboardTeleopAction::QUIT:
            return "QUIT";
    }

    return "UNKNOWN";
}

}  // namespace booster_t2
