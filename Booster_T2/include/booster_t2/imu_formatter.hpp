#pragma once

#include <string>

#include "booster_t2/imu_state.hpp"

namespace booster_t2 {

class ImuFormatter
{
public:
    std::string toText(
        const ImuSample& sample,
        const ImuStatus& status,
        const ImuValidationResult& validation) const;

    std::string toJson(
        const ImuSample& sample,
        const ImuStatus& status,
        const ImuValidationResult& validation) const;
};

}  // namespace booster_t2
