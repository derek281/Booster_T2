#include "booster_t2/head_control_service.hpp"

#include "booster_t2/mock_head_controller.hpp"

namespace booster_t2 {

HeadCommandResult
HeadControlService::executeMock(
    const HeadCommandRequest& request) const
{
    MockHeadController controller;

    return controller.execute(request);
}

}  // namespace booster_t2
