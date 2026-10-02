#include <iostream>
#include <string>

#include "booster_t2/end_effector_formatter.hpp"
#include "booster_t2/end_effector_service.hpp"

int main(int argc, char** argv)
{
    bool json = false;

    booster_t2::EndEffectorOperation operation =
        booster_t2::EndEffectorOperation::
            SINGLE_HAND_CARTESIAN_MOVE;

    for (int i = 1; i < argc; ++i)
    {
        const std::string arg =
            argv[i];

        if (arg == "--json")
        {
            json = true;
        }
        else if (arg == "--single")
        {
            operation =
                booster_t2::EndEffectorOperation::
                    SINGLE_HAND_CARTESIAN_MOVE;
        }
        else if (arg == "--dual")
        {
            operation =
                booster_t2::EndEffectorOperation::
                    DUAL_HAND_CARTESIAN_MOVE;
        }
        else if (arg == "--stop")
        {
            operation =
                booster_t2::EndEffectorOperation::
                    STOP_CARTESIAN_MOVE;
        }
        else if (arg == "--gripper")
        {
            operation =
                booster_t2::EndEffectorOperation::
                    GRIPPER_CONTROL;
        }
        else if (arg == "--dexterous")
        {
            operation =
                booster_t2::EndEffectorOperation::
                    DEXTEROUS_HAND_CONTROL;
        }
    }

    booster_t2::EndEffectorService service;
    booster_t2::EndEffectorFormatter formatter;

    const auto capability =
        service.queryT2(operation);

    if (json)
    {
        std::cout
            << formatter.toJson(capability)
            << std::endl;
    }
    else
    {
        std::cout
            << formatter.toText(capability);
    }

    return 0;
}
