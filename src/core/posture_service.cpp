#include "booster_t2/posture_service.hpp"

#include "booster_t2/mock_posture_controller.hpp"

namespace booster_t2 {

PostureCommandResult
PostureService::executeMock(
    const PostureCommandRequest& request) const
{
    MockPostureController controller;

    return controller.execute(request);
}

}  // namespace booster_t2
