#pragma once

#include <mutex>

#include "booster_t2/head_control.hpp"

namespace booster_t2 {

class HeadControlStore
{
public:
    void update(
        const HeadCommandResult& result);

    HeadCommandResult snapshot() const;

    void clear();

private:
    mutable std::mutex mutex_;

    HeadCommandResult result_;
};

}  // namespace booster_t2
