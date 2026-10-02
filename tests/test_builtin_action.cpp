#include <iostream>
#include <string>

#include "booster_t2/builtin_action_formatter.hpp"
#include "booster_t2/builtin_action_gate.hpp"
#include "booster_t2/builtin_action_service.hpp"
#include "booster_t2/builtin_action_store.hpp"
#include "booster_t2/mock_builtin_action_controller.hpp"

int main()
{
    booster_t2::BuiltinActionGate gate;

    booster_t2::BuiltinActionRequest blocked;

    blocked.type =
        booster_t2::BuiltinActionType::WAVE_HAND;

    blocked.enable_hardware = true;
    blocked.enable_commands = true;
    blocked.explicit_execute = false;

    if (gate.authorize(blocked))
    {
        std::cerr
            << "[FAIL] explicit execute gate"
            << std::endl;

        return 1;
    }

    booster_t2::MockBuiltinActionController controller;
    booster_t2::BuiltinActionService service;

    const booster_t2::BuiltinActionType actions[] = {
        booster_t2::BuiltinActionType::WAVE_HAND,
        booster_t2::BuiltinActionType::HANDSHAKE,
        booster_t2::BuiltinActionType::HAND_ON_CHEST_GREETING,
        booster_t2::BuiltinActionType::BOW_AND_ARROW,
        booster_t2::BuiltinActionType::CHARLESTON_DANCE
    };

    booster_t2::BuiltinActionResult last;

    for (const auto action : actions)
    {
        booster_t2::BuiltinActionRequest req;

        req.type = action;
        req.enable_hardware = true;
        req.enable_commands = true;
        req.explicit_execute = true;

        const auto result =
            service.execute(
                controller,
                req);

        if (
            result.status !=
                booster_t2::BuiltinActionStatus::SUCCESS ||
            !result.sent)
        {
            std::cerr
                << "[FAIL] mock action "
                << booster_t2::builtinActionTypeToString(action)
                << std::endl;

            return 1;
        }

        last = result;
    }

    booster_t2::BuiltinActionStore store;

    store.update(last);

    const auto snapshot =
        store.snapshot();

    if (
        snapshot.type !=
        booster_t2::BuiltinActionType::CHARLESTON_DANCE)
    {
        std::cerr
            << "[FAIL] built-in action store"
            << std::endl;

        return 1;
    }

    booster_t2::BuiltinActionFormatter formatter;

    const auto json =
        formatter.toJson(snapshot);

    if (
        json.find("CHARLESTON_DANCE") ==
        std::string::npos)
    {
        std::cerr
            << "[FAIL] built-in action JSON"
            << std::endl;

        return 1;
    }

    std::cout
        << json
        << std::endl;

    std::cout << "[PASS] explicit execute gate" << std::endl;
    std::cout << "[PASS] WaveHand model" << std::endl;
    std::cout << "[PASS] Handshake model" << std::endl;
    std::cout << "[PASS] HandOnChestGreeting model" << std::endl;
    std::cout << "[PASS] BowAndArrow model" << std::endl;
    std::cout << "[PASS] CharlestonDance model" << std::endl;
    std::cout << "[PASS] built-in action store" << std::endl;
    std::cout << "[PASS] built-in action JSON" << std::endl;
    std::cout << "[PASS] Section 20" << std::endl;

    return 0;
}
