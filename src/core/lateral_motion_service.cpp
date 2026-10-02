#include "booster_t2/lateral_motion_service.hpp"

#include "booster_t2/mock_lateral_motion_controller.hpp"

namespace booster_t2 {

LateralMotionResult
LateralMotionService::executeMock(
    const LateralMotionRequest& request) const
{
    MockLateralMotionController controller;

    return controller.execute(request);
}

}  // namespace booster_t2
