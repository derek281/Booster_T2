#include "booster_t2/dexterous_hand_service.hpp"

namespace booster_t2 {

DexterousResult
DexterousHandService::execute(
    DexterousHandController& controller,
    const DexterousRequest& request) const
{
    return controller.execute(request);
}

}  // namespace booster_t2
