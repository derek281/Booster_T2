#pragma once

#include <mutex>

#include "booster_t2/action_sequence.hpp"

namespace booster_t2 {

class ActionSequenceStore
{
public:
    void update(
        const ActionSequenceResult& result);

    ActionSequenceResult snapshot() const;

private:
    mutable std::mutex mutex_;

    ActionSequenceResult result_;
};

}  // namespace booster_t2
