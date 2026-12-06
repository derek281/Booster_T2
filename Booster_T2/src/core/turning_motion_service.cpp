#include "booster_t2/turning_motion_service.hpp"

#include "booster_t2/mock_turning_motion_controller.hpp"

namespace booster_t2 {

TurningMotionResult
TurningMotionService::executeMock(
    const TurningMotionRequest& request) const
{
    MockTurningMotionController controller;

    return controller.execute(request);
}

}  // namespace booster_t2
