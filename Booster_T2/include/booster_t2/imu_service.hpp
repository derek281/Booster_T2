#pragma once

#include <memory>

#include "booster_t2/imu_source.hpp"
#include "booster_t2/profile.hpp"

namespace booster_t2 {

class ImuService
{
public:
    ImuSample read(
        StartupProfile profile) const;

private:
    std::unique_ptr<ImuSource>
    createSource(
        StartupProfile profile) const;
};

}  // namespace booster_t2
