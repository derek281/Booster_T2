#pragma once

#include <string>

#include "booster_t2/remote_controller_state.hpp"

namespace booster_t2 {

class RemoteControllerFormatter
{
public:
    std::string toText(
        const RemoteControllerSample& sample,
        const RemoteControllerStatus& status,
        const RemoteControllerValidationResult& validation) const;

    std::string toJson(
        const RemoteControllerSample& sample,
        const RemoteControllerStatus& status,
        const RemoteControllerValidationResult& validation) const;
};

}  // namespace booster_t2
