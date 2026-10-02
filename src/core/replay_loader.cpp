#include "booster_t2/replay_loader.hpp"

#include <cctype>
#include <fstream>
#include <limits>
#include <set>


namespace booster_t2
{

namespace
{


bool ExtractUnsigned(
    const std::string& line,
    const std::string& key,
    std::uint64_t& value
)
{
    const std::string token =
        "\"" + key + "\":";

    const auto pos =
        line.find(token);

    if(pos == std::string::npos)
    {
        return false;
    }

    std::size_t i =
        pos + token.size();

    while(
        i < line.size() &&
        std::isspace(
            static_cast<unsigned char>(
                line[i])))
    {
        ++i;
    }

    if(
        i >= line.size() ||
        !std::isdigit(
            static_cast<unsigned char>(
                line[i])))
    {
        return false;
    }

    std::uint64_t result = 0;

    while(
        i < line.size() &&
        std::isdigit(
            static_cast<unsigned char>(
                line[i])))
    {
        const unsigned digit =
            static_cast<unsigned>(
                line[i] - '0');

        if(
            result >
            (
                std::numeric_limits<
                    std::uint64_t>::max() -
                digit
            ) / 10ULL)
        {
            return false;
        }

        result =
            result * 10ULL +
            digit;

        ++i;
    }

    value = result;

    return true;
}


bool ExtractString(
    const std::string& line,
    const std::string& key,
    std::string& value
)
{
    const std::string token =
        "\"" + key + "\":\"";

    const auto pos =
        line.find(token);

    if(pos == std::string::npos)
    {
        return false;
    }

    std::size_t i =
        pos + token.size();

    std::string out;

    bool escaped = false;

    for(; i < line.size(); ++i)
    {
        const char c =
            line[i];

        if(escaped)
        {
            switch(c)
            {
                case '"':
                    out.push_back('"');
                    break;

                case '\\':
                    out.push_back('\\');
                    break;

                case 'n':
                    out.push_back('\n');
                    break;

                case 'r':
                    out.push_back('\r');
                    break;

                case 't':
                    out.push_back('\t');
                    break;

                default:
                    out.push_back(c);
                    break;
            }

            escaped = false;

            continue;
        }

        if(c == '\\')
        {
            escaped = true;

            continue;
        }

        if(c == '"')
        {
            value = out;

            return true;
        }

        out.push_back(c);
    }

    return false;
}


bool ExtractPayloadObject(
    const std::string& line,
    std::string& payload
)
{
    const std::string token =
        "\"payload\":";

    const auto pos =
        line.find(token);

    if(pos == std::string::npos)
    {
        return false;
    }

    std::size_t i =
        pos + token.size();

    while(
        i < line.size() &&
        std::isspace(
            static_cast<unsigned char>(
                line[i])))
    {
        ++i;
    }

    if(
        i >= line.size() ||
        line[i] != '{')
    {
        return false;
    }

    const std::size_t begin = i;

    int depth = 0;

    bool in_string = false;
    bool escaped = false;

    for(; i < line.size(); ++i)
    {
        const char c =
            line[i];

        if(in_string)
        {
            if(escaped)
            {
                escaped = false;

                continue;
            }

            if(c == '\\')
            {
                escaped = true;

                continue;
            }

            if(c == '"')
            {
                in_string = false;
            }

            continue;
        }

        if(c == '"')
        {
            in_string = true;

            continue;
        }

        if(c == '{')
        {
            ++depth;
        }
        else if(c == '}')
        {
            --depth;

            if(depth == 0)
            {
                payload =
                    line.substr(
                        begin,
                        i - begin + 1);

                return true;
            }

            if(depth < 0)
            {
                return false;
            }
        }
    }

    return false;
}


}


bool
ReplayLoader::Load(
    const std::string& file_path
)
{
    loaded_ = false;

    artifact_ =
        ReplayArtifact{};

    frames_.clear();

    std::ifstream file(
        file_path);

    if(!file.is_open())
    {
        return false;
    }

    artifact_.replay_file_path =
        file_path;

    std::string line;

    std::set<ReplayChannel>
        observed_channels;

    bool first = true;

    while(std::getline(file, line))
    {
        if(line.empty())
        {
            continue;
        }

        ReplayFrame frame;

        if(
            !ExtractUnsigned(
                line,
                "timestamp_ns",
                frame.timestamp))
        {
            frames_.clear();

            return false;
        }

        if(
            !ExtractUnsigned(
                line,
                "sequence",
                frame.sequence))
        {
            frames_.clear();

            return false;
        }

        if(
            !ExtractString(
                line,
                "source",
                frame.source))
        {
            frames_.clear();

            return false;
        }

        if(
            !ExtractPayloadObject(
                line,
                frame.payload))
        {
            frames_.clear();

            return false;
        }

        frame.channel =
            ReplayChannelFromSource(
                frame.source);

        if(first)
        {
            artifact_.timestamp_start =
                frame.timestamp;

            first = false;
        }

        artifact_.timestamp_end =
            frame.timestamp;

        observed_channels.insert(
            frame.channel);

        frames_.push_back(
            frame);
    }

    if(frames_.empty())
    {
        return false;
    }

    artifact_.frame_count =
        frames_.size();

    artifact_.channels.assign(
        observed_channels.begin(),
        observed_channels.end());

    loaded_ = true;

    return true;
}


bool
ReplayLoader::IsLoaded() const
{
    return loaded_;
}


const ReplayArtifact&
ReplayLoader::Artifact() const
{
    return artifact_;
}


const std::vector<ReplayFrame>&
ReplayLoader::Frames() const
{
    return frames_;
}


}
