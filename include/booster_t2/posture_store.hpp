#pragma once

#include <mutex>

#include "booster_t2/posture_control.hpp"

namespace booster_t2 {

class PostureStore
{
public:
    void update(
        const PostureCommandResult& result);

    PostureCommandResult snapshot() const;

    void clear();

private:
    mutable std::mutex mutex_;

    PostureCommandResult result_;
};

}  // namespace booster_t2
