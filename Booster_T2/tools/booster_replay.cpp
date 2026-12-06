#include <iostream>


#include "booster_t2/replay_loader.hpp"
#include "booster_t2/replay_validator.hpp"
#include "booster_t2/replay_engine.hpp"
#include "booster_t2/replay_formatter.hpp"



using namespace booster_t2;



int main(
    int argc,
    char** argv
)
{

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 REPLAY CLI\n"
        << " OFFLINE TELEMETRY ONLY\n"
        << "============================================================\n";


    if(argc < 2)
    {
        std::cout
            << "usage: booster_replay <file>\n";

        return 1;
    }



    ReplayLoader loader;


    if(!loader.Load(argv[1]))
    {

        std::cout
            << "[FAIL] cannot load replay file\n";

        return 2;
    }



    ReplayValidator validator;


    auto result =
        validator.Validate(
            loader.Artifact(),
            loader.Frames()
        );



    if(!result.valid)
    {

        std::cout
            << "[FAIL] validation: "
            << result.reason
            << "\n";

        return 3;
    }



    ReplayEngine engine;


    if(!engine.Load(
        loader.Frames()))
    {
        return 4;
    }



    engine.Start();



    std::cout
        << "file="
        << loader.Artifact().replay_file_path
        << "\n";


    std::cout
        << "frames="
        << loader.Artifact().frame_count
        << "\n";



    const auto* frame =
        engine.CurrentFrame();



    if(frame)
    {

        std::cout
            << ReplayFormatter::FormatFrame(
                *frame)
            << "\n";

    }



    std::cout
        << "state="
        << ReplayFormatter::FormatState(
            engine.State())
        << "\n";


    return 0;

}
