#pragma once

#include <string>

#include "booster_t2/discovery.hpp"

namespace booster_t2 {

class DiscoveryFormatter
{
public:
    std::string toText(
        const DiscoveryResult& result) const;

    std::string toJson(
        const DiscoveryResult& result) const;
};

}  // namespace booster_t2
