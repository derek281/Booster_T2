#include "booster_t2/dexterous_hand.hpp"

namespace booster_t2 {

const char*
dexterousSideToString(
    DexterousSide side)
{
    switch (side)
    {
        case DexterousSide::LEFT:
            return "LEFT";

        case DexterousSide::RIGHT:
            return "RIGHT";
    }

    return "UNKNOWN";
}

const char*
dexterousHandTypeToString(
    DexterousHandType type)
{
    switch (type)
    {
        case DexterousHandType::INSPIRE:
            return "INSPIRE";

        case DexterousHandType::INSPIRE_TOUCH:
            return "INSPIRE_TOUCH";

        case DexterousHandType::REVO:
            return "REVO";

        case DexterousHandType::UNKNOWN:
            return "UNKNOWN";
    }

    return "UNKNOWN";
}

const char*
dexterousStatusToString(
    DexterousStatus status)
{
    switch (status)
    {
        case DexterousStatus::UNKNOWN:
            return "UNKNOWN";

        case DexterousStatus::READY:
            return "READY";

        case DexterousStatus::BLOCKED:
            return "BLOCKED";

        case DexterousStatus::SUCCESS:
            return "SUCCESS";

        case DexterousStatus::INVALID_AXIS_COUNT:
            return "INVALID_AXIS_COUNT";

        case DexterousStatus::INVALID_SEQUENCE:
            return "INVALID_SEQUENCE";

        case DexterousStatus::INVALID_ANGLE:
            return "INVALID_ANGLE";

        case DexterousStatus::SERVICE_UNAVAILABLE:
            return "SERVICE_UNAVAILABLE";

        case DexterousStatus::HARDWARE_UNAVAILABLE:
            return "HARDWARE_UNAVAILABLE";

        case DexterousStatus::HAND_TYPE_UNVERIFIED:
            return "HAND_TYPE_UNVERIFIED";

        case DexterousStatus::DAMPING_MODE:
            return "DAMPING_MODE";

        case DexterousStatus::RPC_ERROR:
            return "RPC_ERROR";
    }

    return "UNKNOWN";
}

DexterousCommand
makeOfficialInspireGraspProfile(
    DexterousSide side)
{
    DexterousCommand command;

    command.side = side;
    command.hand_type =
        DexterousHandType::INSPIRE;

    command.axes.clear();

    for (int32_t seq = 0; seq < 6; ++seq)
    {
        DexterousAxisCommand axis;

        axis.seq = seq;

        /*
         * Values copied from Booster's official
         * HandGrasp() SDK example.
         */
        axis.angle = 350;
        axis.force = 400;
        axis.speed = 800;

        command.axes.push_back(axis);
    }

    return command;
}

}  // namespace booster_t2
