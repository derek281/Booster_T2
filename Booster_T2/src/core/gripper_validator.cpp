#include "booster_t2/gripper_validator.hpp"

namespace booster_t2 {

bool
GripperValidator::valid(
    const GripperCommand& command) const
{
    if (
        command.position < 0 ||
        command.position > 1000)
    {
        return false;
    }

    if (
        command.force < 50 ||
        command.force > 1000)
    {
        return false;
    }

    if (
        command.speed < 1 ||
        command.speed > 1000)
    {
        return false;
    }

    return true;
}

}  // namespace booster_t2
