#pragma once

#include "booster_t2/remote_controller_source.hpp"

namespace booster_t2 {

class MockRemoteControllerSource :
    public RemoteControllerSource
{
public:
    RemoteControllerSample read() override;

    const char* backendName() const override;
};

}  // namespace booster_t2
