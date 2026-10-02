#pragma once

#include <array>
#include <cstddef>
#include <string>

namespace booster_t2 {

struct T2ArmJointDescriptor
{
    std::size_t index;
    const char* name;
};

constexpr std::array<T2ArmJointDescriptor, 7>
kT2LeftArmJointMap{{
    {2, "LeftShoulderPitch"},
    {3, "LeftShoulderRoll"},
    {4, "LeftElbowPitch"},
    {5, "LeftElbowYaw"},
    {6, "LeftWristPitch"},
    {7, "LeftWristYaw"},
    {8, "LeftHandRoll"}
}};

constexpr std::array<T2ArmJointDescriptor, 7>
kT2RightArmJointMap{{
    {9,  "RightShoulderPitch"},
    {10, "RightShoulderRoll"},
    {11, "RightElbowPitch"},
    {12, "RightElbowYaw"},
    {13, "RightWristPitch"},
    {14, "RightWristYaw"},
    {15, "RightHandRoll"}
}};

}  // namespace booster_t2
