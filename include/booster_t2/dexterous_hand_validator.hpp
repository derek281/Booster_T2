#pragma once

#include "booster_t2/dexterous_hand.hpp"

namespace booster_t2 {

class DexterousHandValidator
{
public:
    DexterousStatus validate(
        const DexterousCommand& command) const;
};

}  // namespace booster_t2
