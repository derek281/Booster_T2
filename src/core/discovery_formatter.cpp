#include "booster_t2/discovery_formatter.hpp"

#include <sstream>

namespace booster_t2 {

std::string DiscoveryFormatter::toText(
    const DiscoveryResult& r) const
{
    std::ostringstream out;

    out
        << "status="
        << discoveryStatusToString(r.status)
        << "\n"

        << "backend="
        << r.backend
        << "\n"

        << "message="
        << r.message
        << "\n"

        << "robot_valid="
        << (r.robot.valid ? "true" : "false")
        << "\n"

        << "robot_name="
        << r.robot.robot_name
        << "\n"

        << "model="
        << r.robot.model
        << "\n"

        << "serial_number="
        << r.robot.serial_number
        << "\n"

        << "software_version="
        << r.robot.software_version
        << "\n"

        << "sdk_compatible_version="
        << r.robot.sdk_compatible_version
        << "\n"

        << "network_interface="
        << r.robot.network_interface
        << "\n"

        << "robot_address="
        << r.robot.robot_address
        << "\n"

        << "domain_id="
        << r.robot.domain_id
        << "\n"

        << "duration_ns="
        << r.duration_ns
        << "\n";

    return out.str();
}

std::string DiscoveryFormatter::toJson(
    const DiscoveryResult& r) const
{
    std::ostringstream out;

    out
        << "{"

        << "\"status\":\""
        << discoveryStatusToString(r.status)
        << "\","

        << "\"backend\":\""
        << r.backend
        << "\","

        << "\"message\":\""
        << r.message
        << "\","

        << "\"robot\":{"

        << "\"valid\":"
        << (r.robot.valid ? "true" : "false")
        << ","

        << "\"robot_name\":\""
        << r.robot.robot_name
        << "\","

        << "\"model\":\""
        << r.robot.model
        << "\","

        << "\"serial_number\":\""
        << r.robot.serial_number
        << "\","

        << "\"software_version\":\""
        << r.robot.software_version
        << "\","

        << "\"sdk_compatible_version\":\""
        << r.robot.sdk_compatible_version
        << "\","

        << "\"network_interface\":\""
        << r.robot.network_interface
        << "\","

        << "\"robot_address\":\""
        << r.robot.robot_address
        << "\","

        << "\"domain_id\":"
        << r.robot.domain_id

        << "},"

        << "\"duration_ns\":"
        << r.duration_ns

        << "}";

    return out.str();
}

}  // namespace booster_t2
