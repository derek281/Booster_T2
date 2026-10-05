#include <booster/robot/audio/audio_manager.h>
#include <booster/robot/audio/audio_capture_stream.h>
#include <booster/robot/audio/audio_types.h>

#include <atomic>
#include <chrono>
#include <csignal>
#include <iostream>
#include <memory>
#include <thread>

using namespace booster::robot::audio;

static std::atomic<bool> running{true};

static void SignalHandler(int)
{
    running = false;
}

int main()
{
    std::signal(SIGINT, SignalHandler);
    std::signal(SIGTERM, SignalHandler);

    std::cout << "=============================================\n";
    std::cout << " BOOSTER T2 MICROPHONE READER\n";
    std::cout << "=============================================\n";

    AudioManager audio_manager;

    int32_t ret = audio_manager.Init();

    if (ret != 0)
    {
        std::cerr << "AudioManager::Init() failed: "
                  << ret << std::endl;
        return 1;
    }

    std::cout << "Audio manager initialized.\n";

    auto stream = audio_manager.CreateCaptureStream();

    if (!stream)
    {
        std::cerr << "CreateCaptureStream() failed.\n";
        audio_manager.Shutdown();
        return 1;
    }

    AudioCaptureStreamOptions options;

    options.enable_raw_pcm = true;
    options.enable_naec_pcm = false;

    options.requested_raw_format.sample_rate_hz = 16000;
    options.requested_raw_format.channels = 3;
    options.requested_raw_format.bits_per_sample = 16;

    stream->SetFrameCallback(
        [](const AudioCaptureFrame &frame)
        {
            if (!frame.raw_valid)
                return;

            std::cout
                << "frame=" << frame.frame_seq
                << " timestamp=" << frame.timestamp_ms
                << " rate=" << frame.raw_format.sample_rate_hz
                << " channels=" << frame.raw_format.channels
                << " bits=" << frame.raw_format.bits_per_sample
                << " samples/channel="
                << frame.raw_frame_samples_per_channel
                << " total_samples="
                << frame.raw_pcm.size()
                << std::endl;

            if (!frame.raw_pcm.empty())
            {
                std::cout
                    << "  sample[0]="
                    << frame.raw_pcm[0];

                if (frame.raw_pcm.size() > 1)
                    std::cout << " sample[1]="
                              << frame.raw_pcm[1];

                if (frame.raw_pcm.size() > 2)
                    std::cout << " sample[2]="
                              << frame.raw_pcm[2];

                std::cout << std::endl;
            }
        });

    stream->SetStateCallback(
        [](AudioCaptureStreamState state)
        {
            std::cout
                << "Capture state: "
                << static_cast<int32_t>(state)
                << std::endl;
        });

    stream->SetErrorCallback(
        [](const AudioError &error)
        {
            std::cerr
                << "Audio error: code="
                << error.ret_code
                << " message="
                << error.ret_msg
                << std::endl;
        });

    ret = stream->Init(options);

    if (ret != 0)
    {
        std::cerr
            << "AudioCaptureStream::Init() failed: "
            << ret << std::endl;

        audio_manager.Shutdown();
        return 1;
    }

    AudioCaptureStreamInfo info;

    ret = stream->GetInfo(&info);

    if (ret == 0)
    {
        std::cout << "\nNegotiated microphone format:\n";
        std::cout
            << "  rate     : "
            << info.actual_raw_format.sample_rate_hz
            << " Hz\n";
        std::cout
            << "  channels : "
            << info.actual_raw_format.channels
            << "\n";
        std::cout
            << "  bits     : "
            << info.actual_raw_format.bits_per_sample
            << "\n";
    }

    ret = stream->Start();

    if (ret != 0)
    {
        std::cerr
            << "AudioCaptureStream::Start() failed: "
            << ret << std::endl;

        stream->Destroy();
        audio_manager.Shutdown();
        return 1;
    }

    std::cout << "\nMicrophone capture started.\n";
    std::cout << "Speak near the Booster T2 microphone.\n";
    std::cout << "Press Ctrl+C to stop.\n\n";

    while (running)
    {
        std::this_thread::sleep_for(
            std::chrono::milliseconds(100));
    }

    std::cout << "\nStopping microphone...\n";

    stream->Stop();
    stream->Destroy();
    audio_manager.Shutdown();

    std::cout << "Done.\n";

    return 0;
}
