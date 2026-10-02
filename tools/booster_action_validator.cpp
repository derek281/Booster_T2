#include <iostream>
#include <string>

#include "booster_t2/action_validation_formatter.hpp"
#include "booster_t2/action_validation_service.hpp"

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

    booster_t2::ActionValidationRequest request;

    request.action =
        booster_t2::ExtendedAction::GET_UP_V1;

    request.hardware_enabled = true;
    request.commands_enabled = true;
    request.explicit_execute = true;

    request.service_available = true;

    request.mode_known = true;
    request.mode_acceptable = true;

    request.artifact_available = false;
    request.trajectory_id_available = false;

    request.configuration_verified = false;

    booster_t2::ActionValidationService service;

    const auto result =
        service.evaluate(request);

    booster_t2::ActionValidationFormatter formatter;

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
        result.authorized
            ? 0
            : 1;
}
