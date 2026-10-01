#pragma once

#include <string>

#include "booster_t2/odometry_state.hpp"

namespace booster_t2 {

class OdometryFormatter
{
public:
    std::string toText(
        const OdometrySample& sample,
        const OdometryStatus& status,
        const OdometryValidationResult& validation) const;

    std::string toJson(
        const OdometrySample& sample,
        const OdometryStatus& status,
        const OdometryValidationResult& validation) const;
};

}  // namespace booster_t2
