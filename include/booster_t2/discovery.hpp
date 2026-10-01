#pragma once

#include <cstdint>
#include <string>
#include <vector>

namespace booster_t2 {

enum class DiscoveryStatus
{
    UNKNOWN = 0,

    FOUND,

    NOT_FOUND,

    TIMEOUT,

    HARDWARE_PENDING,

    ERROR
};

const char* discoveryStatusToString(
    DiscoveryStatus status);

struct RobotIdentity
{
    std::string robot_name;

    std::string model;

    std::string serial_number;

    std::string software_version;

    std::string sdk_compatible_version;

    std::string network_interface;

    std::string robot_address;

    int domain_id = 0;

    bool valid = false;
};

struct DiscoveryResult
{
    DiscoveryStatus status =
        DiscoveryStatus::UNKNOWN;

    RobotIdentity robot;

    std::string message;

    uint64_t started_at_ns = 0;

    uint64_t finished_at_ns = 0;

    uint64_t duration_ns = 0;
};

class DiscoveryInterface
{
public:
    virtual ~DiscoveryInterface() = default;

    virtual DiscoveryResult discover() = 0;

    virtual const char* backendName() const = 0;
};

}  // namespace booster_t2
