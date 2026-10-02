#include <iostream>
#include <string>

#include "booster_t2/lateral_motion_validator.hpp"
#include "booster_t2/linear_motion_validator.hpp"
#include "booster_t2/locomotion_supervisor.hpp"
#include "booster_t2/omni_motion_validator.hpp"
#include "booster_t2/turning_motion_validator.hpp"

/*
 * Pins the development speed limits at their exact boundaries:
 *   vx   ±1.50 m/s
 *   vy   ±0.50 m/s
 *   vyaw ±1.00 rad/s
 * The limit itself is accepted; limit + 0.01 is rejected.
 */

namespace {

constexpr float kVx = 1.50F;
constexpr float kVy = 0.50F;
constexpr float kVyaw = 1.00F;
constexpr float kOver = 0.01F;

int failures = 0;

void Check(bool ok, const std::string& what)
{
    if (!ok)
    {
        std::cerr << "[FAIL] " << what << std::endl;
        ++failures;
    }
}

booster_t2::LocomotionSupervisorContext GoodContext()
{
    booster_t2::LocomotionSupervisorContext c;
    c.enable_hardware = true;
    c.enable_commands = true;
    c.explicit_execute = true;
    c.operator_deadman = true;
    c.service_available = true;
    c.state_fresh = true;
    c.mode_query_valid = true;
    c.current_mode = 2;
    return c;
}

bool SupervisorAccepts(float vx, float vy, float vyaw)
{
    booster_t2::LocomotionSupervisor supervisor;
    booster_t2::LocomotionCommand command;
    command.vx_mps = vx;
    command.vy_mps = vy;
    command.vyaw_rad_s = vyaw;
    command.duration_ms = 1000;
    return supervisor.evaluate(command, GoodContext()).limits_ok;
}

}  // namespace

int main()
{
    {
        booster_t2::LinearMotionValidator v;
        booster_t2::LinearMotionRequest r;
        r.direction = booster_t2::LinearMotionDirection::FORWARD;
        r.duration_ms = 1000;
        r.speed_mps = kVx;
        Check(v.validate(r).speed_valid, "linear accepts 1.50");
        r.speed_mps = kVx + kOver;
        Check(!v.validate(r).speed_valid, "linear rejects 1.51");
    }
    {
        booster_t2::LateralMotionValidator v;
        booster_t2::LateralMotionRequest r;
        r.direction = booster_t2::LateralDirection::LEFT;
        r.duration_ms = 1000;
        r.speed_mps = kVy;
        Check(v.validate(r).speed_valid, "lateral accepts 0.50");
        r.speed_mps = kVy + kOver;
        Check(!v.validate(r).speed_valid, "lateral rejects 0.51");
    }
    {
        booster_t2::TurningMotionValidator v;
        booster_t2::TurningMotionRequest r;
        r.direction = booster_t2::TurningDirection::LEFT;
        r.duration_ms = 1000;
        r.yaw_rate_rad_s = kVyaw;
        Check(v.validate(r).yaw_rate_valid, "turning accepts 1.00");
        r.yaw_rate_rad_s = kVyaw + kOver;
        Check(!v.validate(r).yaw_rate_valid, "turning rejects 1.01");
    }
    {
        booster_t2::OmniMotionValidator v;
        booster_t2::OmniMotionRequest r;
        r.duration_ms = 1000;
        r.vx_mps = -kVx;
        r.vy_mps = kVy;
        r.vyaw_rad_s = -kVyaw;
        Check(v.validate(r).overall_valid, "omni accepts (-1.50, 0.50, -1.00)");
        auto bad = r;
        bad.vx_mps = -(kVx + kOver);
        Check(!v.validate(bad).vx_valid, "omni rejects vx -1.51");
        bad = r;
        bad.vy_mps = kVy + kOver;
        Check(!v.validate(bad).vy_valid, "omni rejects vy 0.51");
        bad = r;
        bad.vyaw_rad_s = -(kVyaw + kOver);
        Check(!v.validate(bad).vyaw_valid, "omni rejects vyaw -1.01");
    }
    {
        Check(SupervisorAccepts(kVx, -kVy, kVyaw), "supervisor accepts (1.50, -0.50, 1.00)");
        Check(!SupervisorAccepts(kVx + kOver, 0.0F, 0.0F), "supervisor rejects vx 1.51");
        Check(!SupervisorAccepts(0.0F, -(kVy + kOver), 0.0F), "supervisor rejects vy -0.51");
        Check(!SupervisorAccepts(0.0F, 0.0F, kVyaw + kOver), "supervisor rejects vyaw 1.01");
    }

    if (failures)
    {
        return 1;
    }
    std::cout << "[PASS] speed limits: vx ±1.50 m/s, vy ±0.50 m/s, vyaw ±1.00 rad/s" << std::endl;
    return 0;
}
