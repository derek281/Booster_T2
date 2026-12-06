#include <iostream>
#include <string>

#include "booster_t2/dexterous_hand_formatter.hpp"
#include "booster_t2/dexterous_hand_service.hpp"
#include "booster_t2/mock_dexterous_hand_controller.hpp"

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

    booster_t2::DexterousRequest request;

    request.command =
        booster_t2::
            makeOfficialInspireGraspProfile(
                booster_t2::DexterousSide::RIGHT);

    request.hardware_enabled = true;
    request.commands_enabled = true;
    request.explicit_execute = true;
    request.service_available = true;
    request.hand_catalog_available = true;
    request.compatible_hand_confirmed = true;
    request.mode_query_valid = true;
    request.damping_mode = false;

    booster_t2::MockDexterousHandController controller;
    booster_t2::DexterousHandService service;

    const auto result =
        service.execute(
            controller,
            request);

    booster_t2::DexterousHandFormatter formatter;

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
                booster_t2::DexterousStatus::SUCCESS
            ? 0
            : 1;
}
