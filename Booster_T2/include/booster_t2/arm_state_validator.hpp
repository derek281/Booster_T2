#pragma once

#include "booster_t2/arm_state.hpp"

namespace booster_t2 {

struct ArmStateValidationResult
{
    bool connected = false;

    bool left_count_ok = false;
    bool right_count_ok = false;

    bool indices_ok = false;
    bool finite = false;

    bool overall_valid = false;
};

class ArmStateValidator
{
public:
    ArmStateValidationResult validate(
        const ArmState& state) const;
};

}  // namespace booster_t2
