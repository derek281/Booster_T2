#pragma once

#include "booster_t2/head_control.hpp"

namespace booster_t2 {

class HeadControlService
{
public:
    HeadCommandResult executeMock(
        const HeadCommandRequest& request) const;
};

}  // namespace booster_t2
