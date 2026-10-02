#pragma once

#include <mutex>

#include "booster_t2/dexterous_hand.hpp"

namespace booster_t2 {

class DexterousHandStore
{
public:
    void update(
        const DexterousResult& result);

    DexterousResult snapshot() const;

private:
    mutable std::mutex mutex_;
    DexterousResult result_;
};

}  // namespace booster_t2
