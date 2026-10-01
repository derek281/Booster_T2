#include <iostream>
#include <string>

#include "booster_t2/imu_formatter.hpp"
#include "booster_t2/imu_monitor.hpp"
#include "booster_t2/imu_service.hpp"
#include "booster_t2/imu_validator.hpp"

int main(int argc, char** argv)
{
    bool json = false;

    if (
        argc >= 2 &&
        std::string(argv[1]) ==
            "--json")
    {
        json = true;
    }

    booster_t2::ImuService service;

    const auto sample =
        service.read(
            booster_t2::StartupProfile::MOCK);

    booster_t2::ImuMonitor monitor(
        1000000000ULL);

    const auto status =
        monitor.evaluate(
            sample,
            1200000000ULL);

    booster_t2::ImuValidator validator;

    const auto validation =
        validator.validate(sample);

    booster_t2::ImuFormatter formatter;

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
                    booster_t2::ImuHealth::OK &&
                validation.overall_valid
            ? 0
            : 1;
}
