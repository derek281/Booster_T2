#include "booster_t2/imu_validator.hpp"

#include <cmath>

namespace booster_t2 {

namespace {

bool finite3(
    const std::array<double, 3>& v)
{
    return
        std::isfinite(v[0]) &&
        std::isfinite(v[1]) &&
        std::isfinite(v[2]);
}

double norm3(
    const std::array<double, 3>& v)
{
    return std::sqrt(
        v[0] * v[0] +
        v[1] * v[1] +
        v[2] * v[2]);
}

}  // namespace

ImuValidator::ImuValidator(
    const ImuValidationLimits& limits)
    : limits_(limits)
{
}

ImuValidationResult
ImuValidator::validate(
    const ImuSample& sample) const
{
    ImuValidationResult result;

    const bool rpy_finite =
        finite3(sample.rpy);

    const bool gyro_finite =
        finite3(sample.gyro);

    const bool acc_finite =
        finite3(sample.acc);

    result.finite =
        rpy_finite &&
        gyro_finite &&
        acc_finite;

    if (!result.finite)
    {
        result.message =
            "IMU contains non-finite values";

        return result;
    }

    result.gyro_norm =
        norm3(sample.gyro);

    result.acceleration_norm =
        norm3(sample.acc);

    result.rpy_plausible =
        std::abs(sample.rpy[0]) <=
            limits_.max_abs_rpy &&
        std::abs(sample.rpy[1]) <=
            limits_.max_abs_rpy &&
        std::abs(sample.rpy[2]) <=
            limits_.max_abs_rpy;

    result.gyro_plausible =
        result.gyro_norm <=
        limits_.max_gyro_norm;

    result.acceleration_plausible =
        result.acceleration_norm <=
        limits_.max_acceleration_norm;

    result.overall_valid =
        sample.valid &&
        result.rpy_plausible &&
        result.gyro_plausible &&
        result.acceleration_plausible;

    if (result.overall_valid)
    {
        result.message =
            "IMU sample passes development plausibility checks";
    }
    else
    {
        result.message =
            "IMU sample failed development plausibility checks";
    }

    return result;
}

}  // namespace booster_t2
