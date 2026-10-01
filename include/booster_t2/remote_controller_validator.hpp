#pragma once

#include "booster_t2/remote_controller_state.hpp"

namespace booster_t2 {

struct RemoteControllerValidationLimits
{
    float minimum_axis = -1.10F;
    float maximum_axis = 1.10F;
};

class RemoteControllerValidator
{
public:
    explicit RemoteControllerValidator(
        const RemoteControllerValidationLimits& limits =
            RemoteControllerValidationLimits{});

    RemoteControllerValidationResult validate(
        const RemoteControllerSample& sample) const;

private:
    RemoteControllerValidationLimits limits_;
};

}  // namespace booster_t2
