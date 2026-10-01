#pragma once

#include "booster_t2/discovery.hpp"

namespace booster_t2 {

class BoosterDiscovery :
    public DiscoveryInterface
{
public:
    DiscoveryResult discover(
        const DiscoveryOptions& options) override;

    const char* backendName() const override;
};

}  // namespace booster_t2
