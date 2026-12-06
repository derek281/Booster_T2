#include "booster_t2/config_loader.hpp"

#include <algorithm>
#include <cctype>
#include <fstream>
#include <map>
#include <sstream>

namespace booster_t2 {

std::string ConfigLoader::trim(
    const std::string& value)
{
    const auto first =
        std::find_if_not(
            value.begin(),
            value.end(),
            [](unsigned char c)
            {
                return std::isspace(c);
            });

    const auto last =
        std::find_if_not(
            value.rbegin(),
            value.rend(),
            [](unsigned char c)
            {
                return std::isspace(c);
            }).base();

    if (first >= last)
    {
        return {};
    }

    return std::string(first, last);
}

bool ConfigLoader::parseBool(
    const std::string& value,
    bool& result)
{
    if (value == "true" ||
        value == "1" ||
        value == "yes")
    {
        result = true;
        return true;
    }

    if (value == "false" ||
        value == "0" ||
        value == "no")
    {
        result = false;
        return true;
    }

    return false;
}

bool ConfigLoader::load(
    const std::string& path,
    StartupProfile profile,
    ProfileConfig& result,
    std::string& error) const
{
    std::ifstream file(path);

    if (!file)
    {
        error =
            "Cannot open configuration file: " +
            path;

        return false;
    }

    const std::string target_section =
        toString(profile);

    std::string current_section;

    std::map<std::string, std::string> values;

    std::string line;

    while (std::getline(file, line))
    {
        line = trim(line);

        if (line.empty())
        {
            continue;
        }

        if (line[0] == '#')
        {
            continue;
        }

        if (
            line.front() == '[' &&
            line.back() == ']')
        {
            current_section =
                trim(
                    line.substr(
                        1,
                        line.size() - 2));

            continue;
        }

        if (current_section != target_section)
        {
            continue;
        }

        const auto pos =
            line.find('=');

        if (pos == std::string::npos)
        {
            continue;
        }

        const auto key =
            trim(line.substr(0, pos));

        const auto value =
            trim(line.substr(pos + 1));

        values[key] = value;
    }

    if (values.empty())
    {
        error =
            "Profile not found: " +
            target_section;

        return false;
    }

    result = ProfileConfig{};

    result.profile = profile;

    result.robot.network_interface =
        values["network_interface"];

    result.robot.robot_name =
        values["robot_name"];

    try
    {
        result.robot.domain_id =
            std::stoi(
                values["domain_id"]);
    }
    catch (...)
    {
        error =
            "Invalid domain_id in profile: " +
            target_section;

        return false;
    }

    if (!parseBool(
            values["enable_hardware"],
            result.robot.enable_hardware))
    {
        error =
            "Invalid enable_hardware value";

        return false;
    }

    if (!parseBool(
            values["enable_commands"],
            result.robot.enable_commands))
    {
        error =
            "Invalid enable_commands value";

        return false;
    }

    /*
     * Safety contract:
     *
     * MOCK:
     *   hardware OFF
     *   commands OFF
     *
     * REAL_READONLY:
     *   hardware ON
     *   commands OFF
     *
     * REAL_COMMAND:
     *   hardware ON
     *   commands ON
     *
     * The real-command profile is parsed here but
     * execution remains blocked elsewhere until
     * physical robot validation is complete.
     */

    if (
        profile == StartupProfile::MOCK &&
        (result.robot.enable_hardware ||
         result.robot.enable_commands))
    {
        error =
            "mock profile must disable hardware and commands";

        return false;
    }

    if (
        profile == StartupProfile::REAL_READONLY &&
        (!result.robot.enable_hardware ||
         result.robot.enable_commands))
    {
        error =
            "real-readonly must enable hardware and disable commands";

        return false;
    }

    if (
        profile == StartupProfile::REAL_COMMAND &&
        (!result.robot.enable_hardware ||
         !result.robot.enable_commands))
    {
        error =
            "real-command must enable hardware and commands";

        return false;
    }

    return true;
}

}  // namespace booster_t2
