#include <iostream>
#include <string>

#include "booster_t2/remote_controller_formatter.hpp"
#include "booster_t2/remote_controller_monitor.hpp"
#include "booster_t2/remote_controller_service.hpp"
#include "booster_t2/remote_controller_validator.hpp"

int main(int argc, char** argv)
{
    bool json = false;

    if (
        argc >= 2 &&
        std::string(argv[1]) == "--json")
    {
        json = true;
    }

    booster_t2::RemoteControllerService service;

    auto sample =
        service.read(
            booster_t2::StartupProfile::MOCK);

    booster_t2::RemoteControllerMonitor monitor;

    auto status =
        monitor.evaluate(
            sample,
            1200000000ULL);

    booster_t2::RemoteControllerValidator validator;

    auto validation =
        validator.validate(sample);

    booster_t2::RemoteControllerFormatter formatter;

    if (json)
    {
        std::cout
            << formatter.toJson(
                   sample,
                   status,
                   validation)
            << std::endl;
    }
    else
    {
        std::cout
            << formatter.toText(
                   sample,
                   status,
                   validation);
    }

    return
        status.health ==
                    booster_t2::RemoteControllerHealth::OK &&
                validation.overall_valid
            ? 0
            : 1;
}
