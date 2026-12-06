#pragma once

#include "booster_t2/mode_status_provider.hpp"

namespace booster_t2 {

class MockModeStatusProvider :
    public ModeStatusProvider
{
public:
    RobotModeStatus query() override;

    const char* backendName() const override;
};

}  // namespace booster_t2
