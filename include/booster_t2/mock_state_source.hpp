#pragma once

#include "booster_t2/state_store.hpp"

namespace booster_t2 {

class MockStateSource
{
public:
    explicit MockStateSource(
        StateStore& store);

    void publishTestState();

private:
    StateStore& store_;
};

}  // namespace booster_t2
