#pragma once

#include <mutex>

#include "booster_t2/builtin_action.hpp"

namespace booster_t2 {

class BuiltinActionStore
{
public:
    void update(
        const BuiltinActionResult& result);

    BuiltinActionResult snapshot() const;

private:
    mutable std::mutex mutex_;
    BuiltinActionResult result_;
};

}  // namespace booster_t2
