#include <iostream>

#include "booster_t2/action_validation_formatter.hpp"
#include "booster_t2/action_validation_service.hpp"
#include "booster_t2/action_validation_store.hpp"

int main()
{
    using namespace booster_t2;

    ActionValidationService service;

    ActionValidationRequest base;

    base.hardware_enabled = true;
    base.commands_enabled = true;
    base.explicit_execute = true;
    base.service_available = true;

    base.mode_known = true;
    base.mode_acceptable = true;

    base.artifact_available = true;
    base.trajectory_id_available = true;
    base.configuration_verified = true;

    /*
     * T2 supported
     */
    auto getup = base;

    getup.action =
        ExtendedAction::GET_UP_V1;

    auto result =
        service.evaluate(getup);

    if (
        result.status !=
            ActionValidationStatus::AUTHORIZED ||
        !result.authorized)
    {
        std::cerr
            << "[FAIL] supported action authorization"
            << std::endl;

        return 1;
    }

    /*
     * Unsupported T2
     */
    auto record = base;

    record.action =
        ExtendedAction::RECORD_TRAJECTORY;

    result =
        service.evaluate(record);

    if (
        result.status !=
        ActionValidationStatus::
            BLOCKED_UNSUPPORTED_T2)
    {
        std::cerr
            << "[FAIL] unsupported T2 block"
            << std::endl;

        return 1;
    }

    /*
     * Project policy exclusion
     */
    auto custom_control = base;

    custom_control.action =
        ExtendedAction::
            UPPER_BODY_CUSTOM_CONTROL;

    result =
        service.evaluate(custom_control);

    if (
        result.status !=
        ActionValidationStatus::
            BLOCKED_POLICY)
    {
        std::cerr
            << "[FAIL] policy block"
            << std::endl;

        return 1;
    }

    /*
     * Separate dedicated section
     */
    auto gripper = base;

    gripper.action =
        ExtendedAction::GRIPPER_CONTROL;

    result =
        service.evaluate(gripper);

    if (
        result.status !=
        ActionValidationStatus::
            BLOCKED_ALREADY_COVERED)
    {
        std::cerr
            << "[FAIL] covered-action block"
            << std::endl;

        return 1;
    }

    /*
     * Execute confirmation
     */
    auto no_execute = getup;

    no_execute.explicit_execute = false;

    result =
        service.evaluate(no_execute);

    if (
        result.status !=
        ActionValidationStatus::
            BLOCKED_EXECUTE_NOT_CONFIRMED)
    {
        std::cerr
            << "[FAIL] execute gate"
            << std::endl;

        return 1;
    }

    /*
     * Service unavailable
     */
    auto no_service = getup;

    no_service.service_available = false;

    result =
        service.evaluate(no_service);

    if (
        result.status !=
        ActionValidationStatus::
            BLOCKED_SERVICE_UNAVAILABLE)
    {
        std::cerr
            << "[FAIL] service gate"
            << std::endl;

        return 1;
    }

    /*
     * Unknown mode
     */
    auto unknown_mode = getup;

    unknown_mode.mode_known = false;

    result =
        service.evaluate(unknown_mode);

    if (
        result.status !=
        ActionValidationStatus::
            BLOCKED_MODE_UNKNOWN)
    {
        std::cerr
            << "[FAIL] mode-known gate"
            << std::endl;

        return 1;
    }

    /*
     * Unacceptable mode
     */
    auto bad_mode = getup;

    bad_mode.mode_acceptable = false;

    result =
        service.evaluate(bad_mode);

    if (
        result.status !=
        ActionValidationStatus::
            BLOCKED_MODE_UNACCEPTABLE)
    {
        std::cerr
            << "[FAIL] acceptable-mode gate"
            << std::endl;

        return 1;
    }

    /*
     * Load trained trajectory needs artifact.
     */
    auto load = base;

    load.action =
        ExtendedAction::
            LOAD_CUSTOM_TRAINED_TRAJ;

    load.artifact_available = false;

    result =
        service.evaluate(load);

    if (
        result.status !=
        ActionValidationStatus::
            BLOCKED_MISSING_ARTIFACT)
    {
        std::cerr
            << "[FAIL] artifact gate"
            << std::endl;

        return 1;
    }

    /*
     * Activate needs trajectory ID.
     */
    auto activate = base;

    activate.action =
        ExtendedAction::
            ACTIVATE_CUSTOM_TRAINED_TRAJ;

    activate.trajectory_id_available = false;

    result =
        service.evaluate(activate);

    if (
        result.status !=
        ActionValidationStatus::
            BLOCKED_MISSING_TID)
    {
        std::cerr
            << "[FAIL] trajectory ID gate"
            << std::endl;

        return 1;
    }

    /*
     * Configuration-dependent action.
     */
    auto shoot = base;

    shoot.action =
        ExtendedAction::SHOOT;

    shoot.configuration_verified = false;

    result =
        service.evaluate(shoot);

    if (
        result.status !=
        ActionValidationStatus::
            BLOCKED_CONFIGURATION_UNVERIFIED)
    {
        std::cerr
            << "[FAIL] configuration verification gate"
            << std::endl;

        return 1;
    }

    /*
     * Fully verified configuration-dependent action.
     */
    shoot.configuration_verified = true;

    result =
        service.evaluate(shoot);

    if (
        result.status !=
            ActionValidationStatus::AUTHORIZED ||
        !result.authorized)
    {
        std::cerr
            << "[FAIL] verified configuration-dependent action"
            << std::endl;

        return 1;
    }

    ActionValidationStore store;

    store.update(result);

    ActionValidationFormatter formatter;

    const auto json =
        formatter.toJson(
            store.snapshot());

    if (
        json.find("\"AUTHORIZED\"") ==
            std::string::npos)
    {
        std::cerr
            << "[FAIL] validation JSON"
            << std::endl;

        return 1;
    }

    std::cout
        << json
        << std::endl;

    std::cout
        << "[PASS] supported T2 action authorization"
        << std::endl;

    std::cout
        << "[PASS] unsupported T2 block"
        << std::endl;

    std::cout
        << "[PASS] project-policy block"
        << std::endl;

    std::cout
        << "[PASS] dedicated-section block"
        << std::endl;

    std::cout
        << "[PASS] commands/execute gate"
        << std::endl;

    std::cout
        << "[PASS] service gate"
        << std::endl;

    std::cout
        << "[PASS] mode-known gate"
        << std::endl;

    std::cout
        << "[PASS] mode-acceptable gate"
        << std::endl;

    std::cout
        << "[PASS] trained artifact gate"
        << std::endl;

    std::cout
        << "[PASS] trajectory ID gate"
        << std::endl;

    std::cout
        << "[PASS] configuration-dependent gate"
        << std::endl;

    std::cout
        << "[PASS] validation store"
        << std::endl;

    std::cout
        << "[PASS] validation JSON"
        << std::endl;

    std::cout
        << "[PASS] Section 25"
        << std::endl;

    return 0;
}
