#pragma once

#include "booster_t2/keyboard_teleop.hpp"

namespace booster_t2 {

class KeyboardTeleopMapper
{
public:
    explicit KeyboardTeleopMapper(
        KeyboardTeleopConfig config = {});

    KeyboardTeleopEvent map(
        char key) const;

    const KeyboardTeleopConfig& config() const;

private:
    KeyboardTeleopConfig config_;
};

}  // namespace booster_t2
