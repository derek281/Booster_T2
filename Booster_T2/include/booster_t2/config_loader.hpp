#pragma once

#include <string>

#include "booster_t2/profile.hpp"

namespace booster_t2 {

class ConfigLoader
{
public:
    bool load(
        const std::string& path,
        StartupProfile profile,
        ProfileConfig& result,
        std::string& error) const;

private:
    static std::string trim(
        const std::string& value);

    static bool parseBool(
        const std::string& value,
        bool& result);
};

}  // namespace booster_t2
