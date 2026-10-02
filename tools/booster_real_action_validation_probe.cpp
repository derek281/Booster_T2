#include <iostream>
#include <string>

#include <booster/robot/b1/b1_loco_api.hpp>
#include <booster/robot/b1/b1_loco_client.hpp>
#include <booster/robot/channel/channel_factory.hpp>

#include "booster_t2/action_validation_formatter.hpp"
#include "booster_t2/action_validation_service.hpp"

int main(int argc, char** argv)
{
    if (argc < 2)
    {
        std::cout
            << "Usage: "
            << argv[0]
            << " <iface> [domain_id]"
            << std::endl;

        return 1;
    }

    const std::string interface =
        argv[1];

    const int domain_id =
        argc >= 3
            ? std::stoi(argv[2])
            : 0;

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 SECTION 25 REAL PROBE\n"
        << " VALIDATION ONLY — NO ACTION EXECUTION\n"
        << "============================================================\n"
        << "interface=" << interface << "\n"
        << "domain_id=" << domain_id << "\n"
        << "commands_sent=0\n"
        << "GetUp_called=false\n"
        << "LieDown_called=false\n"
        << "LoadCustomTrainedTraj_called=false\n"
        << "ActivateCustomTrainedTraj_called=false\n"
        << "UnloadCustomTrainedTraj_called=false\n"
        << "UpperBodyCustomControl_called=false\n"
        << "============================================================"
        << std::endl;

    booster::robot::ChannelFactory::Instance()->Init(
        domain_id,
        interface);

    booster::robot::b1::B1LocoClient client;

    client.Init();

    booster_t2::ActionValidationRequest request;

    request.action =
        booster_t2::ExtendedAction::GET_UP_V1;

    request.hardware_enabled = true;
    request.commands_enabled = true;

    /*
     * Critical:
     * status-only real probe never confirms execution.
     */
    request.explicit_execute = false;

    request.service_available =
        client.WaitForService(3000);

    if (!request.service_available)
    {
        std::cout
            << "[REAL TEST NOT READY] "
            << "B1LocoClient service unavailable"
            << std::endl;
    }
    else
    {
        std::cout
            << "[PASS] B1LocoClient service available"
            << std::endl;

        booster::robot::b1::
            GetModeResponse mode_response;

        const int32_t mode_rc =
            client.GetMode(mode_response);

        std::cout
            << "GetMode rc="
            << mode_rc
            << std::endl;

        request.mode_known =
            (mode_rc == 0);

        /*
         * We deliberately do not infer that every mode is
         * acceptable here. Physical action/mode compatibility
         * stays action-specific.
         *
         * For a status-only validation probe the execute gate
         * blocks before any command can be authorized.
         */
        request.mode_acceptable = false;
    }

    booster_t2::ActionValidationService service;

    const auto result =
        service.evaluate(request);

    booster_t2::ActionValidationFormatter formatter;

    std::cout
        << formatter.toText(result);

    std::cout
        << "commands_sent=0"
        << std::endl;

    if (!request.service_available)
    {
        return 2;
    }

    if (result.authorized)
    {
        std::cerr
            << "[FAIL] status-only probe became authorized"
            << std::endl;

        return 3;
    }

    std::cout
        << "[PASS] real status-only request remained blocked"
        << std::endl;

    return 0;
}
