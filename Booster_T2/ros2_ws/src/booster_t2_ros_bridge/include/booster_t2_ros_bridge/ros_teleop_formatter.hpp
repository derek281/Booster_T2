#pragma once

#include <string>

#include "booster_t2_ros_bridge/ros_teleop_core.hpp"


namespace booster_t2_ros_bridge
{


class RosTeleopFormatter
{

public:

    static std::string FormatDecision(
        const RosTeleopDecision& decision
    );


};


}
