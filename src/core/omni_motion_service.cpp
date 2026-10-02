#include "booster_t2/omni_motion_service.hpp"

#include "booster_t2/mock_omni_motion_controller.hpp"

namespace booster_t2 {

OmniMotionResult
OmniMotionService::executeMock(
    const OmniMotionRequest& request) const
{
    MockOmniMotionController controller;

    return controller.execute(request);
}

}  // namespace booster_t2
