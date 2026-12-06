#include "booster_t2/remote_controller_state.hpp"

namespace booster_t2 {

const char* remoteControllerHealthToString(
    RemoteControllerHealth health)
{
    switch (health)
    {
        case RemoteControllerHealth::UNKNOWN:
            return "UNKNOWN";
        case RemoteControllerHealth::OK:
            return "OK";
        case RemoteControllerHealth::STALE:
            return "STALE";
        case RemoteControllerHealth::DISCONNECTED:
            return "DISCONNECTED";
        case RemoteControllerHealth::INVALID:
            return "INVALID";
        case RemoteControllerHealth::ERROR:
            return "ERROR";
    }

    return "UNKNOWN";
}

const char* remoteControllerEventToString(
    uint32_t event)
{
    switch (event)
    {
        case 0:
            return "NONE";
        case 0x600:
            return "AXIS";
        case 0x602:
            return "HAT";
        case 0x603:
            return "BUTTON_DOWN";
        case 0x604:
            return "BUTTON_UP";
        case 0x606:
            return "REMOVE";
        default:
            return "UNKNOWN_EVENT";
    }
}

}  // namespace booster_t2
