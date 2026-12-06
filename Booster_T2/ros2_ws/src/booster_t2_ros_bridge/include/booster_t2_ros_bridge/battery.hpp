#pragma once
#include <cmath>
#include <limits>
#include "sensor_msgs/msg/battery_state.hpp"
// The SDK's rt/battery_state (voltage V, current A, soc %) as a standard ROS BatteryState.
// Only what the SDK reports is filled; the rest stays NaN / UNKNOWN (never guessed).
namespace booster_t2_ros_bridge {
inline sensor_msgs::msg::BatteryState battery_to_ros(float voltage, float current, float soc_percent) {
    constexpr float nan = std::numeric_limits<float>::quiet_NaN();
    sensor_msgs::msg::BatteryState msg;
    msg.header.frame_id = "battery";
    msg.voltage = std::isfinite(voltage) ? voltage : nan;
    msg.current = std::isfinite(current) ? current : nan;
    msg.percentage = std::isfinite(soc_percent) && soc_percent >= 0.0f && soc_percent <= 100.0f ? soc_percent / 100.0f : nan;
    msg.temperature = nan;
    msg.charge = nan;
    msg.capacity = nan;
    msg.design_capacity = nan;
    // The SDK message has no charging flag: do not infer it from the sign of the current.
    msg.power_supply_status = sensor_msgs::msg::BatteryState::POWER_SUPPLY_STATUS_UNKNOWN;
    msg.power_supply_health = sensor_msgs::msg::BatteryState::POWER_SUPPLY_HEALTH_UNKNOWN;
    msg.power_supply_technology = sensor_msgs::msg::BatteryState::POWER_SUPPLY_TECHNOLOGY_UNKNOWN;
    msg.present = true;
    return msg;
}
}
