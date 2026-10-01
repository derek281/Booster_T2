#pragma once

#include <string>

namespace booster_t2 {

struct RobotConfig
{
    std::string network_interface;
    std::string robot_name;

    int domain_id = 0;

    bool enable_hardware = false;
    bool enable_commands = false;
};

}  // namespace booster_t2
