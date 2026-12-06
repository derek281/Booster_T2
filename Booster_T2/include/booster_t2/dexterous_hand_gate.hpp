#pragma once

#include "booster_t2/dexterous_hand.hpp"

namespace booster_t2 {

class DexterousHandGate
{
public:
    DexterousStatus evaluate(
        const DexterousRequest& request) const;
};

}  // namespace booster_t2
