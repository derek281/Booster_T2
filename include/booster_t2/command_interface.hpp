#pragma once

namespace booster_t2 {

class CommandInterface
{
public:
    virtual ~CommandInterface() = default;

    virtual bool commandsEnabled() const = 0;

    virtual bool stop() = 0;

    virtual bool move(
        double vx,
        double vy,
        double vyaw) = 0;
};

}  // namespace booster_t2
