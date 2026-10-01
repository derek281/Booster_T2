#include "booster_t2/remote_controller_validator.hpp"

#include <cmath>

namespace booster_t2 {

RemoteControllerValidator::
RemoteControllerValidator(
    const RemoteControllerValidationLimits& limits)
    : limits_(limits)
{
}

RemoteControllerValidationResult
RemoteControllerValidator::validate(
    const RemoteControllerSample& sample) const
{
    RemoteControllerValidationResult result;

    result.finite =
        std::isfinite(sample.lx) &&
        std::isfinite(sample.ly) &&
        std::isfinite(sample.rx) &&
        std::isfinite(sample.ry);

    if (!result.finite)
    {
        result.message =
            "Non-finite controller axis";

        return result;
    }

    const auto inRange =
        [this](float value)
        {
            return
                value >= limits_.minimum_axis &&
                value <= limits_.maximum_axis;
        };

    result.lx_in_range = inRange(sample.lx);
    result.ly_in_range = inRange(sample.ly);
    result.rx_in_range = inRange(sample.rx);
    result.ry_in_range = inRange(sample.ry);

    result.axes_in_range =
        result.lx_in_range &&
        result.ly_in_range &&
        result.rx_in_range &&
        result.ry_in_range;

    result.overall_valid =
        sample.valid &&
        result.axes_in_range;

    result.message =
        result.overall_valid
            ? "Controller state valid"
            : "Controller state validation failed";

    return result;
}

}  // namespace booster_t2
