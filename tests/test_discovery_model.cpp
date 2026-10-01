#include <iostream>
#include <string>

#include "booster_t2/discovery.hpp"

int main()
{
    booster_t2::DiscoveryResult result;

    result.status =
        booster_t2::DiscoveryStatus::FOUND;

    result.robot.robot_name =
        "mock_booster_t2";

    result.robot.model =
        "T2";

    result.robot.serial_number =
        "MOCK-SERIAL-001";

    result.robot.software_version =
        "mock";

    result.robot.sdk_compatible_version =
        "1.7.3";

    result.robot.network_interface =
        "mock0";

    result.robot.robot_address =
        "mock";

    result.robot.domain_id = 0;

    result.robot.valid = true;

    result.started_at_ns =
        1000000000ULL;

    result.finished_at_ns =
        1200000000ULL;

    result.duration_ns =
        result.finished_at_ns -
        result.started_at_ns;

    result.message =
        "Mock Booster T2 discovered";

    std::cout
        << "status="
        << booster_t2::discoveryStatusToString(
            result.status)
        << std::endl;

    std::cout
        << "robot_name="
        << result.robot.robot_name
        << std::endl;

    std::cout
        << "model="
        << result.robot.model
        << std::endl;

    std::cout
        << "serial_number="
        << result.robot.serial_number
        << std::endl;

    std::cout
        << "sdk_compatible_version="
        << result.robot.sdk_compatible_version
        << std::endl;

    std::cout
        << "network_interface="
        << result.robot.network_interface
        << std::endl;

    std::cout
        << "domain_id="
        << result.robot.domain_id
        << std::endl;

    std::cout
        << "duration_ns="
        << result.duration_ns
        << std::endl;

    if (
        result.status !=
        booster_t2::DiscoveryStatus::FOUND)
    {
        std::cerr
            << "[FAIL] discovery status"
            << std::endl;

        return 1;
    }

    if (!result.robot.valid)
    {
        std::cerr
            << "[FAIL] robot identity invalid"
            << std::endl;

        return 1;
    }

    if (result.robot.model != "T2")
    {
        std::cerr
            << "[FAIL] model"
            << std::endl;

        return 1;
    }

    if (result.duration_ns != 200000000ULL)
    {
        std::cerr
            << "[FAIL] duration calculation"
            << std::endl;

        return 1;
    }

    std::cout
        << "[PASS] Section 06-01 discovery model"
        << std::endl;

    return 0;
}
