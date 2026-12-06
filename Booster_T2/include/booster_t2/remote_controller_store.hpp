#pragma once

#include <mutex>

#include "booster_t2/remote_controller_state.hpp"

namespace booster_t2 {

class RemoteControllerStore
{
public:
    void update(
        const RemoteControllerSample& sample);

    RemoteControllerSample snapshot() const;

    void clear();

private:
    mutable std::mutex mutex_;

    RemoteControllerSample sample_;
};

}  // namespace booster_t2
