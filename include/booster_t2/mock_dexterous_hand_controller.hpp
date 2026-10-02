#pragma once

#include "booster_t2/dexterous_hand_controller.hpp"

namespace booster_t2 {

class MockDexterousHandController :
    public DexterousHandController
{
public:
    DexterousResult execute(
        const DexterousRequest& request) override;
};

}  // namespace booster_t2
