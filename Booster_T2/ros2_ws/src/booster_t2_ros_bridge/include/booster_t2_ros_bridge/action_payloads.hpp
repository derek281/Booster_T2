#pragma once
#include "booster/third_party/nlohmann_json/json.hpp"
#include <string>
// Mirrors the approved Python action catalog; contract tests detect drift.
namespace booster_t2_ros_bridge {
inline bool valid_action_payload(int64_t api, const std::string& body) {
    using nlohmann::json;
    const auto payload = body.empty() ? json::object() : json::parse(body);
    static const auto catalog = json::parse(R"CATALOG([{"api_id":2000,"body":{"mode":1}},{"api_id":2000,"body":{"mode":2}},{"api_id":2000,"body":{"mode":0}},{"api_id":2008,"body":{"version":0}},{"api_id":2025,"body":{"mode":2,"version":0}},{"api_id":2007,"body":{}},{"api_id":2005,"body":{"hand_index":1,"hand_action":0}},{"api_id":2015,"body":{"hand_action":0}},{"api_id":2050,"body":{"up":true}},{"api_id":2029,"body":{"dance_id":10}},{"api_id":2029,"body":{"dance_id":11}},{"api_id":2047,"body":{}},{"api_id":2010,"body":{"hand_index":0,"mode":0,"motion_param":{"position":1000,"force":100,"speed":200}}},{"api_id":2010,"body":{"hand_index":0,"mode":0,"motion_param":{"position":0,"force":100,"speed":200}}},{"api_id":2010,"body":{"hand_index":1,"mode":0,"motion_param":{"position":1000,"force":100,"speed":200}}},{"api_id":2010,"body":{"hand_index":1,"mode":0,"motion_param":{"position":0,"force":100,"speed":200}}},{"api_id":2013,"body":{"hand_index":0,"hand_type":0,"finger_params":[{"seq":0,"angle":1000,"force":400,"speed":800},{"seq":1,"angle":1000,"force":400,"speed":800},{"seq":2,"angle":1000,"force":400,"speed":800},{"seq":3,"angle":1000,"force":400,"speed":800},{"seq":4,"angle":1000,"force":400,"speed":800},{"seq":5,"angle":1000,"force":400,"speed":800}]}},{"api_id":2013,"body":{"hand_index":0,"hand_type":0,"finger_params":[{"seq":0,"angle":350,"force":400,"speed":800},{"seq":1,"angle":350,"force":400,"speed":800},{"seq":2,"angle":350,"force":400,"speed":800},{"seq":3,"angle":350,"force":400,"speed":800},{"seq":4,"angle":350,"force":400,"speed":800},{"seq":5,"angle":350,"force":400,"speed":800}]}},{"api_id":2013,"body":{"hand_index":0,"hand_type":0,"finger_params":[{"seq":0,"angle":350,"force":400,"speed":800},{"seq":1,"angle":350,"force":400,"speed":800},{"seq":2,"angle":350,"force":400,"speed":800},{"seq":3,"angle":350,"force":400,"speed":800},{"seq":4,"angle":350,"force":400,"speed":800},{"seq":5,"angle":350,"force":400,"speed":800}]}},{"api_id":2013,"body":{"hand_index":1,"hand_type":0,"finger_params":[{"seq":0,"angle":1000,"force":400,"speed":800},{"seq":1,"angle":1000,"force":400,"speed":800},{"seq":2,"angle":1000,"force":400,"speed":800},{"seq":3,"angle":1000,"force":400,"speed":800},{"seq":4,"angle":1000,"force":400,"speed":800},{"seq":5,"angle":1000,"force":400,"speed":800}]}},{"api_id":2013,"body":{"hand_index":1,"hand_type":0,"finger_params":[{"seq":0,"angle":350,"force":400,"speed":800},{"seq":1,"angle":350,"force":400,"speed":800},{"seq":2,"angle":350,"force":400,"speed":800},{"seq":3,"angle":350,"force":400,"speed":800},{"seq":4,"angle":350,"force":400,"speed":800},{"seq":5,"angle":350,"force":400,"speed":800}]}},{"api_id":2013,"body":{"hand_index":1,"hand_type":0,"finger_params":[{"seq":0,"angle":350,"force":400,"speed":800},{"seq":1,"angle":350,"force":400,"speed":800},{"seq":2,"angle":350,"force":400,"speed":800},{"seq":3,"angle":350,"force":400,"speed":800},{"seq":4,"angle":350,"force":400,"speed":800},{"seq":5,"angle":350,"force":400,"speed":800}]}},{"api_id":2004,"body":{"pitch":0.0,"yaw":0.0}},{"api_id":2004,"body":{"pitch":0.0,"yaw":0.3}},{"api_id":2004,"body":{"pitch":0.0,"yaw":-0.3}},{"api_id":2004,"body":{"pitch":0.3,"yaw":0.0}},{"api_id":2004,"body":{"pitch":-0.3,"yaw":0.0}}])CATALOG");
    for (const auto& entry : catalog) {
        if (entry["api_id"] != api) continue;
        if (entry["body"] == payload) return true;
        // Custom Inspire grasp: same profile and a uniform closure on six axes.
        if (api == 2013 && payload.contains("finger_params") && payload["finger_params"].size() == 6) {
            auto expected = entry["body"];
            const auto angle = payload["finger_params"][0].at("angle").get<int>();
            if (angle < 350 || angle > 1000) continue;
            for (auto& finger : expected["finger_params"]) finger["angle"] = angle;
            if (expected == payload) return true;
        }
    }
    return false;
}
}
