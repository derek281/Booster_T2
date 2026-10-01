#pragma once

#include <memory>

#include "booster_t2/profile.hpp"
#include "booster_t2/remote_controller_source.hpp"

namespace booster_t2 {

class RemoteControllerService
{
public:
    RemoteControllerSample read(
        StartupProfile profile) const;

private:
    std::unique_ptr<RemoteControllerSource>
    createSource(
        StartupProfile profile) const;
};

}  // namespace booster_t2
