#include "booster_t2/gripper_service.hpp"

namespace booster_t2 {

GripperResult
GripperService::execute(
    GripperController& controller,
    const GripperRequest& request) const
{
    return controller.execute(request);
}

}  // namespace booster_t2
