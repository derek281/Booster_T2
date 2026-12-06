#include <filesystem>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

#include "booster_t2/replay_data.hpp"
#include "booster_t2/replay_loader.hpp"
#include "booster_t2/replay_validator.hpp"
#include "booster_t2/replay_engine.hpp"
#include "booster_t2/replay_formatter.hpp"


using namespace booster_t2;


int main()
{
    const std::filesystem::path path =
        "/tmp/booster_t2_section31.jsonl";

    {
        std::ofstream out(path);

        out
            << "{\"timestamp_ns\":1000000001,"
            << "\"sequence\":1,"
            << "\"source\":\"imu\","
            << "\"payload\":{\"valid\":true,\"roll\":0.01}}\n";

        out
            << "{\"timestamp_ns\":1000000002,"
            << "\"sequence\":2,"
            << "\"source\":\"odometry\","
            << "\"payload\":{\"x\":1.0,\"y\":2.0}}\n";

        out
            << "{\"timestamp_ns\":1000000003,"
            << "\"sequence\":3,"
            << "\"source\":\"gamepad_teleop\","
            << "\"payload\":{\"motion_authorized\":false,"
            << "\"stop_required\":true}}\n";

        out
            << "{\"timestamp_ns\":1000000004,"
            << "\"sequence\":4,"
            << "\"source\":\"locomotion_supervisor\","
            << "\"payload\":{\"authorized\":false}}\n";
    }


    ReplayLoader loader;


    if(!loader.Load(path.string()))
    {
        std::cout
            << "[FAIL] Section 30 JSONL load"
            << std::endl;

        return 1;
    }


    if(
        !loader.IsLoaded() ||
        loader.Frames().size() != 4 ||
        loader.Artifact().frame_count != 4)
    {
        std::cout
            << "[FAIL] replay loader state"
            << std::endl;

        return 1;
    }


    std::cout
        << "[PASS] Section 30 JSONL loading"
        << std::endl;


    const auto& frames =
        loader.Frames();


    if(
        frames[0].sequence != 1 ||
        frames[0].timestamp != 1000000001ULL ||
        frames[0].source != "imu" ||
        frames[0].channel != ReplayChannel::IMU)
    {
        std::cout
            << "[FAIL] IMU frame preservation"
            << std::endl;

        return 1;
    }


    if(
        frames[2].source != "gamepad_teleop" ||
        frames[2].channel !=
            ReplayChannel::GAMEPAD_TELEOP)
    {
        std::cout
            << "[FAIL] gamepad source mapping"
            << std::endl;

        return 1;
    }


    if(
        frames[3].source !=
            "locomotion_supervisor" ||
        frames[3].channel !=
            ReplayChannel::LOCOMOTION_SUPERVISOR)
    {
        std::cout
            << "[FAIL] supervisor source mapping"
            << std::endl;

        return 1;
    }


    ReplayValidator validator;


    const auto validation =
        validator.Validate(
            loader.Artifact(),
            frames);


    if(!validation.valid)
    {
        std::cout
            << "[FAIL] replay validation: "
            << validation.reason
            << std::endl;

        return 1;
    }


    std::cout
        << "[PASS] replay validation"
        << std::endl;


    ReplayEngine engine;


    if(!engine.Load(frames))
    {
        std::cout
            << "[FAIL] engine load"
            << std::endl;

        return 1;
    }


    if(!engine.Start())
    {
        std::cout
            << "[FAIL] engine start"
            << std::endl;

        return 1;
    }


    const ReplayFrame* current =
        engine.CurrentFrame();


    if(
        current == nullptr ||
        current->sequence != 1)
    {
        std::cout
            << "[FAIL] first replay frame"
            << std::endl;

        return 1;
    }


    std::cout
        << ReplayFormatter::FormatFrame(
               *current)
        << std::endl;


    if(!engine.Step())
    {
        std::cout
            << "[FAIL] replay step 2"
            << std::endl;

        return 1;
    }


    current =
        engine.CurrentFrame();


    if(
        current == nullptr ||
        current->sequence != 2)
    {
        std::cout
            << "[FAIL] replay ordering"
            << std::endl;

        return 1;
    }


    while(
        engine.State() ==
        ReplayRuntimeState::RUNNING)
    {
        if(!engine.Step())
        {
            std::cout
                << "[FAIL] replay step"
                << std::endl;

            return 1;
        }
    }


    if(
        engine.State() !=
        ReplayRuntimeState::FINISHED)
    {
        std::cout
            << "[FAIL] finished state"
            << std::endl;

        return 1;
    }


    std::cout
        << "[PASS] replay ordering"
        << std::endl;

    std::cout
        << "[PASS] finished state"
        << std::endl;


    /*
     * Generic future source must remain replayable.
     */
    if(
        ReplayChannelFromSource(
            "future_sensor") !=
        ReplayChannel::GENERIC)
    {
        std::cout
            << "[FAIL] generic future source"
            << std::endl;

        return 1;
    }


    std::cout
        << "[PASS] generic source support"
        << std::endl;


    /*
     * Invalid sequence ordering.
     */
    auto invalid =
        frames;

    invalid[2].sequence = 1;


    if(
        validator.Validate(
            loader.Artifact(),
            invalid).valid)
    {
        std::cout
            << "[FAIL] invalid sequence accepted"
            << std::endl;

        return 1;
    }


    std::cout
        << "[PASS] invalid sequence rejected"
        << std::endl;


    /*
     * Invalid timestamp ordering.
     */
    invalid =
        frames;

    invalid[2].timestamp = 1;


    if(
        validator.Validate(
            loader.Artifact(),
            invalid).valid)
    {
        std::cout
            << "[FAIL] invalid timestamp accepted"
            << std::endl;

        return 1;
    }


    std::cout
        << "[PASS] invalid timestamp rejected"
        << std::endl;


    std::filesystem::remove(path);


    std::cout
        << "[PASS] Section 31 replay framework"
        << std::endl;


    return 0;
}
