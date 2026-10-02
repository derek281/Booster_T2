#pragma once

#include "booster_t2/dexterous_hand.hpp"

namespace booster_t2 {

class DexterousHandController
{
public:
    virtual ~DexterousHandController() = default;

    virtual DexterousResult execute(
        const DexterousRequest& request) = 0;
};

}  // namespace booster_t2
