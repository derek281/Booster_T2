#pragma once

#include <memory>

#include "booster_t2/odometry_source.hpp"
#include "booster_t2/profile.hpp"

namespace booster_t2 {

class OdometryService
{
public:
    OdometrySample read(
        StartupProfile profile) const;

private:
    std::unique_ptr<OdometrySource>
    createSource(
        StartupProfile profile) const;
};

}  // namespace booster_t2
