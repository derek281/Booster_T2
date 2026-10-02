#pragma once

#include "booster_t2/dexterous_hand_controller.hpp"

namespace booster_t2 {

class DexterousHandService
{
public:
    DexterousResult execute(
        DexterousHandController& controller,
        const DexterousRequest& request) const;
};

}  // namespace booster_t2
