#include "booster_t2/linear_motion_service.hpp"

#include "booster_t2/mock_linear_motion_controller.hpp"

namespace booster_t2 {

LinearMotionResult
LinearMotionService::executeMock(
    const LinearMotionRequest& request) const
{
    MockLinearMotionController controller;

    return controller.execute(request);
}

}  // namespace booster_t2
