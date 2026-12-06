#include "booster_t2_ros_bridge/battery.hpp"
#include <cmath>
#include <iostream>
int main() {
    using booster_t2_ros_bridge::battery_to_ros;
    using sensor_msgs::msg::BatteryState;
    auto m = battery_to_ros(48.6f, -5.5f, 82.0f);
    if (std::fabs(m.voltage - 48.6f) > 1e-4 || std::fabs(m.current + 5.5f) > 1e-4) return 1;
    if (std::fabs(m.percentage - 0.82f) > 1e-4) return 2;  // SDK soc is percent, ROS is 0..1
    if (m.power_supply_status != BatteryState::POWER_SUPPLY_STATUS_UNKNOWN) return 3;  // never inferred
    if (!std::isnan(m.temperature) || !m.present) return 4;
    if (!std::isnan(battery_to_ros(48.0f, 0.0f, 140.0f).percentage)) return 5;  // out of range: unknown, not clamped
    if (!std::isnan(battery_to_ros(NAN, NAN, NAN).voltage)) return 6;
    std::cout << "Battery relay conversion passed\n";
    return 0;
}
