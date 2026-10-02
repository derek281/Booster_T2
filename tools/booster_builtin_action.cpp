#include <iostream>
#include <string>

#include "booster_t2/builtin_action_formatter.hpp"
#include "booster_t2/builtin_action_service.hpp"
#include "booster_t2/mock_builtin_action_controller.hpp"

int main(int argc, char** argv)
{
    bool json = false;

    for (int i = 1; i < argc; ++i)
    {
        if (
            std::string(argv[i]) ==
            "--json")
        {
            json = true;
        }
    }

    booster_t2::BuiltinActionRequest request;

    request.type =
        booster_t2::BuiltinActionType::WAVE_HAND;

    request.enable_hardware = true;
    request.enable_commands = true;
    request.explicit_execute = true;

    booster_t2::MockBuiltinActionController controller;
    booster_t2::BuiltinActionService service;

    const auto result =
        service.execute(
            controller,
            request);

    booster_t2::BuiltinActionFormatter formatter;

    if (json)
    {
        std::cout
            << formatter.toJson(result)
            << std::endl;
    }
    else
    {
        std::cout
            << formatter.toText(result);
    }

    return
        result.status ==
                booster_t2::BuiltinActionStatus::SUCCESS
            ? 0
            : 1;
}
