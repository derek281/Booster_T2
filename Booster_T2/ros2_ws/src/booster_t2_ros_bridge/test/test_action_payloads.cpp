#include "booster_t2_ros_bridge/action_payloads.hpp"
#include <iostream>
int main() {
    using booster_t2_ros_bridge::valid_action_payload;
    if (!valid_action_payload(2000, "{\"mode\":1}")) return 1;
    if (!valid_action_payload(2005, "{\"hand_index\":1,\"hand_action\":0}")) return 2;
    if (valid_action_payload(2000, "{\"mode\":3}")) return 3; // Soccer is not T2.
    if (valid_action_payload(2004, "{\"pitch\":10,\"yaw\":0}")) return 4;
    if (valid_action_payload(2001, "{\"vx\":1}")) return 5; // No velocity through motion RPC.
    auto hand = nlohmann::json::parse("{\"hand_index\":0,\"hand_type\":0,\"finger_params\":[]}");
    for (int i = 0; i < 6; ++i) hand["finger_params"].push_back({{"seq",i},{"angle",675},{"force",400},{"speed",800}});
    if (!valid_action_payload(2013, hand.dump())) return 6;
    hand["finger_params"][0]["angle"] = 2000;
    if (valid_action_payload(2013, hand.dump())) return 7;
    std::cout << "Action payload validation passed\n";
    return 0;
}
