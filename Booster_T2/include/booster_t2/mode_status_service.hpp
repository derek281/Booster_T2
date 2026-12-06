#pragma once

#include <memory>

#include "booster_t2/mode_status_provider.hpp"
#include "booster_t2/profile.hpp"

namespace booster_t2 {

class ModeStatusService
{
public:
    RobotModeStatus query(
        StartupProfile profile) const;

private:
    std::unique_ptr<ModeStatusProvider>
    createProvider(
        StartupProfile profile) const;
};

}  // namespace booster_t2
