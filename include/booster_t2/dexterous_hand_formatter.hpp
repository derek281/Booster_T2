#pragma once

#include <string>

#include "booster_t2/dexterous_hand.hpp"

namespace booster_t2 {

class DexterousHandFormatter
{
public:
    std::string toText(
        const DexterousResult& result) const;

    std::string toJson(
        const DexterousResult& result) const;
};

}  // namespace booster_t2
