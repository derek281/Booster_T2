#pragma once

#include <memory>

#include "booster_t2/discovery.hpp"
#include "booster_t2/profile.hpp"

namespace booster_t2 {

class DiscoveryService
{
public:
    DiscoveryResult discover(
        StartupProfile profile,
        const DiscoveryOptions& options) const;

private:
    std::unique_ptr<DiscoveryInterface>
    createBackend(
        StartupProfile profile) const;
};

}  // namespace booster_t2
