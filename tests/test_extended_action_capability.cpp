#include <iostream>

#include "booster_t2/extended_action_capability.hpp"
#include "booster_t2/extended_action_formatter.hpp"

int main()
{
    using namespace booster_t2;

    const auto catalog =
        makeT2ExtendedActionCatalog();

    if (catalog.empty())
    {
        std::cerr
            << "[FAIL] empty catalog"
            << std::endl;

        return 1;
    }

    const auto expect =
        [&catalog](
            ExtendedAction action,
            ActionCapabilityState state)
        {
            const auto* item =
                findExtendedActionCapability(
                    catalog,
                    action);

            return
                item != nullptr &&
                item->state == state &&
                !item->executable_in_section24;
        };

    if (!expect(
            ExtendedAction::WAVE_HAND,
            ActionCapabilityState::
                ALREADY_IMPLEMENTED))
    {
        std::cerr
            << "[FAIL] WaveHand classification"
            << std::endl;

        return 1;
    }

    if (!expect(
            ExtendedAction::LIE_DOWN,
            ActionCapabilityState::
                T2_SUPPORTED))
    {
        std::cerr
            << "[FAIL] LieDown classification"
            << std::endl;

        return 1;
    }

    if (!expect(
            ExtendedAction::GET_UP_V1,
            ActionCapabilityState::
                T2_SUPPORTED))
    {
        std::cerr
            << "[FAIL] GetUp V1 classification"
            << std::endl;

        return 1;
    }

    if (!expect(
            ExtendedAction::GET_UP_V2,
            ActionCapabilityState::
                NOT_T2_SUPPORTED))
    {
        std::cerr
            << "[FAIL] GetUp V2 classification"
            << std::endl;

        return 1;
    }

    if (!expect(
            ExtendedAction::
                GET_UP_WITH_MODE_WALKING_V1,
            ActionCapabilityState::
                T2_SUPPORTED))
    {
        std::cerr
            << "[FAIL] walking GetUpWithMode"
            << std::endl;

        return 1;
    }

    if (!expect(
            ExtendedAction::
                GET_UP_WITH_MODE_SOCCER,
            ActionCapabilityState::
                NOT_T2_SUPPORTED))
    {
        std::cerr
            << "[FAIL] soccer mode classification"
            << std::endl;

        return 1;
    }

    if (!expect(
            ExtendedAction::
                LOAD_CUSTOM_TRAINED_TRAJ,
            ActionCapabilityState::
                T2_SUPPORTED_REQUIRES_ARTIFACT))
    {
        std::cerr
            << "[FAIL] trained load classification"
            << std::endl;

        return 1;
    }

    if (!expect(
            ExtendedAction::
                ACTIVATE_CUSTOM_TRAINED_TRAJ,
            ActionCapabilityState::
                T2_SUPPORTED_REQUIRES_ARTIFACT))
    {
        std::cerr
            << "[FAIL] trained activate classification"
            << std::endl;

        return 1;
    }

    if (!expect(
            ExtendedAction::
                UNLOAD_CUSTOM_TRAINED_TRAJ,
            ActionCapabilityState::
                T2_SUPPORTED_REQUIRES_ARTIFACT))
    {
        std::cerr
            << "[FAIL] trained unload classification"
            << std::endl;

        return 1;
    }

    if (!expect(
            ExtendedAction::
                GET_TRAINED_TRAJ_STATUS,
            ActionCapabilityState::
                T2_SUPPORTED))
    {
        std::cerr
            << "[FAIL] trained status classification"
            << std::endl;

        return 1;
    }

    if (!expect(
            ExtendedAction::RECORD_TRAJECTORY,
            ActionCapabilityState::
                NOT_T2_SUPPORTED))
    {
        std::cerr
            << "[FAIL] RecordTrajectory classification"
            << std::endl;

        return 1;
    }

    if (!expect(
            ExtendedAction::REPLAY_TRAJECTORY,
            ActionCapabilityState::
                NOT_T2_SUPPORTED))
    {
        std::cerr
            << "[FAIL] ReplayTrajectory classification"
            << std::endl;

        return 1;
    }

    if (!expect(
            ExtendedAction::
                UPPER_BODY_CUSTOM_CONTROL,
            ActionCapabilityState::
                EXCLUDED_BY_POLICY))
    {
        std::cerr
            << "[FAIL] UpperBodyCustomControl policy"
            << std::endl;

        return 1;
    }

    if (!expect(
            ExtendedAction::SHOOT,
            ActionCapabilityState::
                CONFIGURATION_DEPENDENT))
    {
        std::cerr
            << "[FAIL] Shoot classification"
            << std::endl;

        return 1;
    }

    for (const auto& item : catalog)
    {
        if (item.executable_in_section24)
        {
            std::cerr
                << "[FAIL] Section 24 must be read-only"
                << std::endl;

            return 1;
        }
    }

    ExtendedActionFormatter formatter;

    const auto json =
        formatter.toJson(catalog);

    if (
        json.find(
            "\"LOAD_CUSTOM_TRAINED_TRAJ\"") ==
            std::string::npos ||
        json.find(
            "\"EXCLUDED_BY_POLICY\"") ==
            std::string::npos)
    {
        std::cerr
            << "[FAIL] JSON catalog"
            << std::endl;

        return 1;
    }

    std::cout
        << "[PASS] Section 20 actions classified"
        << std::endl;

    std::cout
        << "[PASS] T2 LieDown capability"
        << std::endl;

    std::cout
        << "[PASS] GetUp V1/V2 distinction"
        << std::endl;

    std::cout
        << "[PASS] GetUpWithMode T2 walking-only distinction"
        << std::endl;

    std::cout
        << "[PASS] custom trained trajectory T2 capability"
        << std::endl;

    std::cout
        << "[PASS] RecordTrajectory blocked for T2"
        << std::endl;

    std::cout
        << "[PASS] ReplayTrajectory blocked for T2"
        << std::endl;

    std::cout
        << "[PASS] configuration-dependent actions classified"
        << std::endl;

    std::cout
        << "[PASS] UpperBodyCustomControl excluded"
        << std::endl;

    std::cout
        << "[PASS] Section 24 executes zero actions"
        << std::endl;

    std::cout
        << "[PASS] Section 24"
        << std::endl;

    return 0;
}
