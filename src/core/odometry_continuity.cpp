#include "booster_t2/odometry_continuity.hpp"

#include <cmath>

namespace booster_t2 {

OdometryContinuityChecker::
OdometryContinuityChecker(
    const OdometryContinuityLimits& limits)
    : limits_(limits)
{
}

OdometryDelta
OdometryContinuityChecker::compare(
    const OdometrySample& previous,
    const OdometrySample& current) const
{
    OdometryDelta delta;

    if (
        !previous.valid ||
        !current.valid)
    {
        return delta;
    }

    delta.dx =
        current.x -
        previous.x;

    delta.dy =
        current.y -
        previous.y;

    delta.dtheta =
        current.theta -
        previous.theta;

    delta.distance =
        std::sqrt(
            delta.dx * delta.dx +
            delta.dy * delta.dy);

    delta.valid = true;

    delta.jump_detected =
        delta.distance >
            limits_.max_position_jump_m ||
        std::abs(delta.dtheta) >
            limits_.max_theta_jump;

    return delta;
}

}  // namespace booster_t2
