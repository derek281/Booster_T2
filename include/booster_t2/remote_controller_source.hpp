#pragma once

#include "booster_t2/remote_controller_state.hpp"

namespace booster_t2 {

class RemoteControllerSource
{
public:
    virtual ~RemoteControllerSource() = default;

    virtual RemoteControllerSample read() = 0;

    virtual const char* backendName() const = 0;
};

}  // namespace booster_t2
