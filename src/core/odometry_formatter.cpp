#include "booster_t2/odometry_formatter.hpp"

#include <iomanip>
#include <sstream>

namespace booster_t2 {

std::string OdometryFormatter::toText(
    const OdometrySample& s,
    const OdometryStatus& h,
    const OdometryValidationResult& v) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(6)

        << "health="
        << odometryHealthToString(
            h.health)
        << "\n"

        << "connected="
        << (s.connected ? "true" : "false")
        << "\n"

        << "valid="
        << (s.valid ? "true" : "false")
        << "\n"

        << "timestamp_ns="
        << s.timestamp_ns
        << "\n"

        << "age_ns="
        << h.age_ns
        << "\n"

        << "x="
        << s.x
        << "\n"

        << "y="
        << s.y
        << "\n"

        << "theta="
        << s.theta
        << "\n"

        << "finite="
        << (v.finite ? "true" : "false")
        << "\n"

        << "position_plausible="
        << (
            v.position_plausible
                ? "true"
                : "false")
        << "\n"

        << "theta_plausible="
        << (
            v.theta_plausible
                ? "true"
                : "false")
        << "\n"

        << "validation="
        << (
            v.overall_valid
                ? "PASS"
                : "FAIL")
        << "\n"

        << "source="
        << s.source
        << "\n"

        << "message="
        << s.message
        << "\n";

    return out.str();
}

std::string OdometryFormatter::toJson(
    const OdometrySample& s,
    const OdometryStatus& h,
    const OdometryValidationResult& v) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(6)

        << "{"

        << "\"health\":\""
        << odometryHealthToString(
            h.health)
        << "\","

        << "\"connected\":"
        << (s.connected ? "true" : "false")
        << ","

        << "\"valid\":"
        << (s.valid ? "true" : "false")
        << ","

        << "\"timestamp_ns\":"
        << s.timestamp_ns
        << ","

        << "\"age_ns\":"
        << h.age_ns
        << ","

        << "\"x\":"
        << s.x
        << ","

        << "\"y\":"
        << s.y
        << ","

        << "\"theta\":"
        << s.theta
        << ","

        << "\"finite\":"
        << (v.finite ? "true" : "false")
        << ","

        << "\"position_plausible\":"
        << (
            v.position_plausible
                ? "true"
                : "false")
        << ","

        << "\"theta_plausible\":"
        << (
            v.theta_plausible
                ? "true"
                : "false")
        << ","

        << "\"validation_pass\":"
        << (
            v.overall_valid
                ? "true"
                : "false")
        << ","

        << "\"source\":\""
        << s.source
        << "\""

        << "}";

    return out.str();
}

}  // namespace booster_t2
