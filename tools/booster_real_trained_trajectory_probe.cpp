#include <iostream>
#include <string>

#include <booster/robot/b1/b1_loco_api.hpp>
#include <booster/robot/b1/b1_loco_client.hpp>
#include <booster/robot/channel/channel_factory.hpp>
#include <booster/robot/common/robot_shared.hpp>

int main(int argc, char** argv)
{
    if (argc < 2)
    {
        std::cout
            << "Usage: "
            << argv[0]
            << " <iface> [domain_id]"
            << std::endl;

        return 1;
    }

    const std::string interface =
        argv[1];

    const int domain_id =
        argc >= 3
            ? std::stoi(argv[2])
            : 0;

    std::cout
        << "============================================================\n"
        << " BOOSTER T2 SECTION 27 REAL PROBE\n"
        << " TRAINED TRAJECTORY STATUS ONLY\n"
        << "============================================================\n"
        << "interface=" << interface << "\n"
        << "domain_id=" << domain_id << "\n"
        << "commands_sent=0\n"
        << "LoadCustomTrainedTraj_called=false\n"
        << "ActivateCustomTrainedTraj_called=false\n"
        << "UnloadCustomTrainedTraj_called=false\n"
        << "RecordTrajectory_called=false\n"
        << "ReplayTrajectory_called=false\n"
        << "============================================================"
        << std::endl;

    booster::robot::ChannelFactory::Instance()->Init(
        domain_id,
        interface);

    booster::robot::b1::B1LocoClient client;

    client.Init();

    if (!client.WaitForService(3000))
    {
        std::cout
            << "[REAL TEST NOT READY] "
            << "B1LocoClient service unavailable"
            << std::endl;

        return 2;
    }

    booster::robot::b1::
        GetTrainedTrajStatusResponse response;

    const int32_t rc =
        client.GetTrainedTrajStatus(
            response);

    std::cout
        << "GetTrainedTrajStatus rc="
        << rc
        << std::endl;

    if (rc != 0)
    {
        std::cout
            << "[REVIEW] trained trajectory status query failed"
            << std::endl;

        return 3;
    }

    const int status_value =
        static_cast<int>(
            response.status_);

    std::cout
        << "status="
        << status_value
        << std::endl;

    std::cout
        << "traj_id="
        << response.traj_id_
        << std::endl;

    if (
        response.status_ ==
        booster::robot::
            TrainedTrajStatus::kIdle)
    {
        std::cout
            << "state=IDLE"
            << std::endl;
    }
    else if (
        response.status_ ==
        booster::robot::
            TrainedTrajStatus::kRunning)
    {
        std::cout
            << "state=RUNNING"
            << std::endl;
    }
    else
    {
        std::cout
            << "state=UNKNOWN"
            << std::endl;
    }

    std::cout
        << "commands_sent=0"
        << std::endl;

    std::cout
        << "[PASS] trained trajectory status query"
        << std::endl;

    return 0;
}
