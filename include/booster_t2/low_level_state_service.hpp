#pragma once

#include <memory>

#include "booster_t2/low_level_state.hpp"
#include "booster_t2/low_level_state_source.hpp"
#include "booster_t2/profile.hpp"

namespace booster_t2 {

class LowLevelStateService
{
public:
    LowLevelStateSnapshot read(
        StartupProfile profile) const;

private:
    std::unique_ptr<LowLevelStateSource>
    createSource(
        StartupProfile profile) const;
};

}  // namespace booster_t2
