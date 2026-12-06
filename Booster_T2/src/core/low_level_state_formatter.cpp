#include "booster_t2/low_level_state_formatter.hpp"

#include <iomanip>
#include <sstream>

namespace booster_t2 {

std::string
LowLevelStateFormatter::toText(
    const LowLevelStateSnapshot& s,
    const LowLevelStateStatus& h) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(4)

        << "health="
        << lowLevelStateHealthToString(
            h.health)
        << "\n"

        << "connected="
        << (s.connected ? "true" : "false")
        << "\n"

        << "valid="
        << (s.valid ? "true" : "false")
        << "\n"

        << "sequence="
        << s.sequence
        << "\n"

        << "timestamp_ns="
        << s.timestamp_ns
        << "\n"

        << "age_ns="
        << h.age_ns
        << "\n"

        << "imu.valid="
        << (s.imu.valid ? "true" : "false")
        << "\n"

        << "imu.rpy="
        << s.imu.rpy[0]
        << ","
        << s.imu.rpy[1]
        << ","
        << s.imu.rpy[2]
        << "\n"

        << "imu.gyro="
        << s.imu.gyro[0]
        << ","
        << s.imu.gyro[1]
        << ","
        << s.imu.gyro[2]
        << "\n"

        << "imu.acc="
        << s.imu.acc[0]
        << ","
        << s.imu.acc[1]
        << ","
        << s.imu.acc[2]
        << "\n"

        << "serial_motor_count="
        << s.serial_motors.size()
        << "\n"

        << "parallel_motor_count="
        << s.parallel_motors.size()
        << "\n"

        << "source="
        << s.source
        << "\n"

        << "message="
        << s.message
        << "\n";

    return out.str();
}

std::string
LowLevelStateFormatter::toJson(
    const LowLevelStateSnapshot& s,
    const LowLevelStateStatus& h) const
{
    std::ostringstream out;

    out
        << std::fixed
        << std::setprecision(6)

        << "{"

        << "\"health\":\""
        << lowLevelStateHealthToString(
            h.health)
        << "\","

        << "\"connected\":"
        << (s.connected ? "true" : "false")
        << ","

        << "\"valid\":"
        << (s.valid ? "true" : "false")
        << ","

        << "\"sequence\":"
        << s.sequence
        << ","

        << "\"timestamp_ns\":"
        << s.timestamp_ns
        << ","

        << "\"age_ns\":"
        << h.age_ns
        << ","

        << "\"imu\":{"

        << "\"valid\":"
        << (s.imu.valid ? "true" : "false")
        << ","

        << "\"rpy\":["
        << s.imu.rpy[0]
        << ","
        << s.imu.rpy[1]
        << ","
        << s.imu.rpy[2]
        << "],"

        << "\"gyro\":["
        << s.imu.gyro[0]
        << ","
        << s.imu.gyro[1]
        << ","
        << s.imu.gyro[2]
        << "],"

        << "\"acc\":["
        << s.imu.acc[0]
        << ","
        << s.imu.acc[1]
        << ","
        << s.imu.acc[2]
        << "]"

        << "},"

        << "\"serial_motor_count\":"
        << s.serial_motors.size()
        << ","

        << "\"parallel_motor_count\":"
        << s.parallel_motors.size()
        << ","

        << "\"serial_motors\":[";

    for (
        std::size_t i = 0;
        i < s.serial_motors.size();
        ++i)
    {
        if (i != 0)
        {
            out << ",";
        }

        const auto& m =
            s.serial_motors[i];

        out
            << "{"
            << "\"index\":"
            << i
            << ","
            << "\"dq\":"
            << m.dq
            << ","
            << "\"ddq\":"
            << m.ddq
            << ","
            << "\"tau_est\":"
            << m.tau_est
            << ","
            << "\"valid\":"
            << (m.valid ? "true" : "false")
            << "}";
    }

    out
        << "],"

        << "\"parallel_motors\":[";

    for (
        std::size_t i = 0;
        i < s.parallel_motors.size();
        ++i)
    {
        if (i != 0)
        {
            out << ",";
        }

        const auto& m =
            s.parallel_motors[i];

        out
            << "{"
            << "\"index\":"
            << i
            << ","
            << "\"dq\":"
            << m.dq
            << ","
            << "\"ddq\":"
            << m.ddq
            << ","
            << "\"tau_est\":"
            << m.tau_est
            << ","
            << "\"valid\":"
            << (m.valid ? "true" : "false")
            << "}";
    }

    out
        << "],"

        << "\"source\":\""
        << s.source
        << "\","

        << "\"message\":\""
        << s.message
        << "\""

        << "}";

    return out.str();
}

}  // namespace booster_t2
