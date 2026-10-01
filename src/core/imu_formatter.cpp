#include "booster_t2/imu_formatter.hpp"

#include <iomanip>
#include <sstream>

namespace booster_t2 {

std::string ImuFormatter::toText(
    const ImuSample& s,
    const ImuStatus& h,
    const ImuValidationResult& v) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(6)

        << "health="
        << imuHealthToString(h.health)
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

        << "rpy="
        << s.rpy[0]
        << ","
        << s.rpy[1]
        << ","
        << s.rpy[2]
        << "\n"

        << "gyro="
        << s.gyro[0]
        << ","
        << s.gyro[1]
        << ","
        << s.gyro[2]
        << "\n"

        << "acc="
        << s.acc[0]
        << ","
        << s.acc[1]
        << ","
        << s.acc[2]
        << "\n"

        << "gyro_norm="
        << v.gyro_norm
        << "\n"

        << "acceleration_norm="
        << v.acceleration_norm
        << "\n"

        << "finite="
        << (v.finite ? "true" : "false")
        << "\n"

        << "rpy_plausible="
        << (v.rpy_plausible ? "true" : "false")
        << "\n"

        << "gyro_plausible="
        << (v.gyro_plausible ? "true" : "false")
        << "\n"

        << "acceleration_plausible="
        << (
            v.acceleration_plausible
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

std::string ImuFormatter::toJson(
    const ImuSample& s,
    const ImuStatus& h,
    const ImuValidationResult& v) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(6)

        << "{"

        << "\"health\":\""
        << imuHealthToString(h.health)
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

        << "\"rpy\":["
        << s.rpy[0]
        << ","
        << s.rpy[1]
        << ","
        << s.rpy[2]
        << "],"

        << "\"gyro\":["
        << s.gyro[0]
        << ","
        << s.gyro[1]
        << ","
        << s.gyro[2]
        << "],"

        << "\"acc\":["
        << s.acc[0]
        << ","
        << s.acc[1]
        << ","
        << s.acc[2]
        << "],"

        << "\"gyro_norm\":"
        << v.gyro_norm
        << ","

        << "\"acceleration_norm\":"
        << v.acceleration_norm
        << ","

        << "\"finite\":"
        << (v.finite ? "true" : "false")
        << ","

        << "\"rpy_plausible\":"
        << (
            v.rpy_plausible
                ? "true"
                : "false")
        << ","

        << "\"gyro_plausible\":"
        << (
            v.gyro_plausible
                ? "true"
                : "false")
        << ","

        << "\"acceleration_plausible\":"
        << (
            v.acceleration_plausible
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
