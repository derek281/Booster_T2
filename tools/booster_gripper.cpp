#include <iostream>
#include <string>

#include "booster_t2/gripper_formatter.hpp"
#include "booster_t2/gripper_service.hpp"
#include "booster_t2/mock_gripper_controller.hpp"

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

    booster_t2::GripperRequest request;

    request.command.side =
        booster_t2::GripperSide::RIGHT;

    request.command.mode =
        booster_t2::GripperMode::POSITION;

    request.command.position = 500;
    request.command.force = 200;
    request.command.speed = 200;

    request.hardware_enabled = true;
    request.commands_enabled = true;
    request.explicit_execute = true;
    request.service_available = true;
    request.hand_catalog_available = true;
    request.compatible_gripper_confirmed = true;
    request.mode_query_valid = true;
    request.damping_mode = false;

    booster_t2::MockGripperController controller;
    booster_t2::GripperService service;

    const auto result =
        service.execute(
            controller,
            request);

    booster_t2::GripperFormatter formatter;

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
                booster_t2::GripperStatus::SUCCESS
            ? 0
            : 1;
}
