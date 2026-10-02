#include "booster_t2/dexterous_hand_validator.hpp"

#include <array>

namespace booster_t2 {

DexterousStatus
DexterousHandValidator::validate(
    const DexterousCommand& command) const
{
    /*
     * This Section 23 implementation is intentionally
     * restricted to the verified Inspire/RH56 contract.
     *
     * Inspire Touch and Revo exist in the enum, but their
     * physical command conventions were not established
     * by the Section 23 inspection output.
     */
    if (
        command.hand_type !=
        DexterousHandType::INSPIRE)
    {
        return DexterousStatus::
            HAND_TYPE_UNVERIFIED;
    }

    /*
     * Official Booster examples use seq 0..5.
     */
    if (command.axes.size() != 6)
    {
        return DexterousStatus::
            INVALID_AXIS_COUNT;
    }

    std::array<bool, 6> seen{
        false,
        false,
        false,
        false,
        false,
        false
    };

    for (const auto& axis : command.axes)
    {
        if (
            axis.seq < 0 ||
            axis.seq > 5)
        {
            return DexterousStatus::
                INVALID_SEQUENCE;
        }

        if (seen[axis.seq])
        {
            return DexterousStatus::
                INVALID_SEQUENCE;
        }

        seen[axis.seq] = true;

        /*
         * The local SDK explicitly documents
         * Inspire RH56 angle scale as 0..1000.
         */
        if (
            axis.angle < 0 ||
            axis.angle > 1000)
        {
            return DexterousStatus::
                INVALID_ANGLE;
        }

        /*
         * Do NOT invent generic force/speed ranges here.
         *
         * Section 23 physical execution uses only the
         * official Booster example profile:
         *
         * force = 400
         * speed = 800
         */
        if (
            axis.force != 400 ||
            axis.speed != 800)
        {
            return DexterousStatus::BLOCKED;
        }
    }

    for (bool present : seen)
    {
        if (!present)
        {
            return DexterousStatus::
                INVALID_SEQUENCE;
        }
    }

    return DexterousStatus::READY;
}

}  // namespace booster_t2
