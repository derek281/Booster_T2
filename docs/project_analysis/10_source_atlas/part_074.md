# Source atlas · Part 74

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_073.md) · [Next part](part_075.md)

<a id="f-b6c005a68c3141"></a>

#### 10.764 Booster_T2/docs/section05/state_interfaces.txt

- Package and format — · text · mode depends on caller. 657 lines.
- Role state interfaces — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:29:#include <booster_fastdds/fastdds/dds/subscriber/Subscriber.hpp>
    2  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:30:#include <booster_fastdds/fastdds/dds/subscriber/DataReader.hpp>
    3  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:31:#include <booster_fastdds/fastdds/dds/subscriber/DataReaderListener.hpp>
    4  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:32:#include <booster_fastdds/fastdds/dds/subscriber/SampleInfo.hpp>
    5  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:33:#include <booster_fastdds/fastdds/dds/subscriber/qos/DataReaderQos.hpp>
    6  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:34:#include <booster_fastdds/fastdds/dds/subscriber/qos/SubscriberQos.hpp>
    7  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:65:using DdsSubscriber = booster_eprosima::fastdds::dds::Subscriber;
    8  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:66:using DdsSubscriberPtr = std::shared_ptr<DdsSubscriber>;
    9  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:78:using DdsSubscriberQos = booster_eprosima::fastdds::dds::SubscriberQos;
   10  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:96:    // 0 means unbounded. Generic subscribers use a bounded queue by default.
   11  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_factory_model.hpp:28:        subscriber_->delete_datareader(subscriber_->lookup_datareader(channel_name.c_str()));
   12  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_factory_model.hpp:98:        topic_channel->SetReader(subscriber_, reader_qos, cb, executor_options);
   13  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_factory_model.hpp:104:    DdsSubscriberPtr subscriber_;
   14  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_factory_model.hpp:111:    DdsSubscriberQos subscriber_qos_;
   15  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_topic_channel.hpp:37:        const DdsSubscriberPtr &subscriber,
   16  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_topic_channel.hpp:41:        if (subscriber == nullptr || topic_ == nullptr) {
   17  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_topic_channel.hpp:42:            std::cerr << "Failed to create reader: subscriber or topic is not initialized." << std::endl;
   18  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_topic_channel.hpp:49:            subscriber->create_datareader(topic_.get(), qos, listener_.get()),
   19  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info.hpp:16:// Unified JSON-backed device / catalog info (IMU sensors, hands, robot model, and
   20  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp:5: * ImuInfoList, HandList, RobotModel, CameraList, Camera.
   21  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp:9:#include <booster/idl/b1/ImuInfo.h>
   22  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp:18: * Fill ImuInfoList from DeviceInfo when kind_ is kSensors (GetSensors RPC body in json_).
   23  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp:19: * Otherwise clears imu_list.
   24  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp:21:/** @brief Converts sensor DeviceInfo to ImuInfoList, clearing on kind mismatch. */
   25  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp:22:void ImuInfoListFromDeviceInfo(booster_interface::msg::ImuInfoList &imu_list,
   26  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_server.hpp:7:#include <booster/robot/channel/channel_subscriber.hpp>
   27  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_server.hpp:43:    std::shared_ptr<ChannelSubscriber<booster_msgs::msg::RpcReqMsg>> channel_subscriber_;
   28  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_client.hpp:14:#include <booster/robot/channel/channel_subscriber.hpp>
   29  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_client.hpp:69:    std::shared_ptr<ChannelSubscriber<booster_msgs::msg::RpcRespMsg>> channel_subscriber_;
   30  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp:62:     * @param timeout_ms Maximum wait duration in milliseconds.
   31  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp:207:     * @brief Query IMU devices (static catalog from robot_config). RPC JSON uses field "imus".
   32  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp:208:     * @param[out] info kind_ is kSensors; json_ holds RPC body. Use booster::robot::ImuInfoListFromDeviceInfo(list, info)
   33  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp:787:     * @brief Reset the robot's odometry
   34  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp:790:    int32_t ResetOdometry() {
   35  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp:791:        return SendApiRequest(LocoApiId::kResetOdometry, "");
   36  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:15:#include <booster/idl/b1/Odometer.h>
   37  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:19:#include <booster/robot/channel/channel_subscriber.hpp>
   38  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:28: * @brief Blocking planar-position helper built on B1LocoClient and odometry.
   39  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:34: * The controller subscribes to kTopicOdometerState and repeatedly streams
   40  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:36: * for odometry, resets the odometry origin, and may block for several seconds.
   41  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:37: * Translation methods use the reset odometry frame; they do not provide path
   42  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:48:     * @brief Initializes transport, odometry tracking, and the locomotion client.
   43  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:50:     * The constructor waits up to five seconds for odometry, then retries
   44  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:51:     * ResetOdometry() up to five times. A reset failure is logged but does not
   45  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:56:     * @throws std::runtime_error If no odometry message is received within
   46  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:69:            if (!RetryApiCall([this]() { return client_.ResetOdometry(); },
   47  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:70:                              "ResetOdometry",
   48  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:73:                std::cerr << "[ERROR] ResetOdometry failed after retries."
   49  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:84:    /** @brief Stops motion and closes the odometry subscriber. */
   50  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:102:     * @brief Moves to an absolute point in the current odometry frame.
   51  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:110:     * @param vel Positive maximum planar speed in metres per second.
   52  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:112:     * raised while reading odometry or sending commands.
   53  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:114:     * blocked robot, or stale-but-readable odometry can prevent it from
   54  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:190:     * @brief Moves by an offset from the current odometry position.
   55  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:192:     * The offset is added in odometry-frame axes, not rotated by the robot's
   56  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:195:     * @param dx X offset in metres in the odometry frame.
   57  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:196:     * @param dy Y offset in metres in the odometry frame.
   58  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:197:     * @param vel Positive maximum planar speed in metres per second.
   59  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:210:     * Rotation is measured by integrating wrapped odometry-yaw changes, which
   60  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:267:     * @brief Stops the robot and releases the odometry subscription.
   61  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:286:            channel_subscriber_(
   62  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:287:                kTopicOdometerState,
   63  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:292:            channel_subscriber_.InitChannel();
   64  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:296:            channel_subscriber_.CloseChannel();
   65  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:311:            const auto *odom =
   66  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:312:                static_cast<const booster_interface::msg::Odometer *>(msg);
   67  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:314:            x_ = odom->x();
   68  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:315:            y_ = odom->y();
   69  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:316:            theta_ = odom->theta();
   70  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:326:        ChannelSubscriber<booster_interface::msg::Odometer> channel_subscriber_;
   71  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:371:                throw std::runtime_error("Odometer not responding.");
   72  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:33:static const std::string kTopicFallDown = "rt/fall_down";
   73  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:35:/** @brief Planar odometry topic used by MoveController. @note Supported model: K1 | T1 | T2 */
   74  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:36:static const std::string kTopicOdometerState = "rt/odometer_state";
   75  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:55:static const std::string kTopicRobotStates = "rt/robot_states";
   76  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:95: * @brief ROS-compatible odometry topic.
   77  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:99:static const std::string kTopicRosOdometer = "rt/odom";
   78  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:102: * @brief ROS-compatible IMU topic.
   79  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:106:static const std::string kTopicRosImu = "rt/imu/data";
   80  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:113:static const std::string kTopicRosJointStates = "rt/joint_states";
   81  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:247:enum RemoteControllerEvent {
   82  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_api.hpp:115:    kResetOdometry = 2031,                    ///< Reset the robot odometry origin.
   83  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_api.hpp:128:    kGetSensors = 2044,                       ///< Query the configured IMU sensor catalog.
   84  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp:21:#include <booster/robot/channel/channel_subscriber.hpp>
   85  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp:57: * Construction enables B1LocoClient::UpperBodyCustomControl() and subscribes
   86  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp:281:            channel_subscriber_(
   87  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp:287:            channel_subscriber_.InitChannel();
   88  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp:291:            channel_subscriber_.CloseChannel();
   89  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp:329:        ChannelSubscriber<booster_interface::msg::LowState> channel_subscriber_;
   90  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:1:#ifndef __BOOSTER_ROBOTICS_SDK_CHANNEL_SUBSCRIBER_HPP__
   91  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:2:#define __BOOSTER_ROBOTICS_SDK_CHANNEL_SUBSCRIBER_HPP__
   92  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:13:using ChannelSubscriberOverflowPolicy = common::DdsExecutorOverflowPolicy;
   93  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:15:using ChannelSubscriberMetrics = common::DdsReaderExecutorMetrics;
   94  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:17:/** @brief Reliability and callback queue options for a subscriber. */
   95  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:18:struct ChannelSubscriberOptions {
   96  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:23:/** @brief Typed DDS subscriber wrapper. */
   97  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:25:class ChannelSubscriber {
   98  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:27:    /** @brief Creates a subscriber with optional reliability. */
   99  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:28:    explicit ChannelSubscriber(const std::string &channel_name, bool reliable = false) :
  100  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:33:    /** @brief Creates a subscriber with explicit executor options. */
  101  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:34:    explicit ChannelSubscriber(
  102  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:36:        const ChannelSubscriberOptions &options) :
  103  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:44:    /** @brief Creates a subscriber and callback with optional reliability. */
  104  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:45:    explicit ChannelSubscriber(const std::string &channel_name,
  105  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:56:    /** @brief Creates a subscriber, callback and executor options. */
  106  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:57:    explicit ChannelSubscriber(
  107  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:60:        const ChannelSubscriberOptions &options) :
  108  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:75:            std::cout << "ChannelSubscriber::InitChannel: setting reliability: "
  109  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:84:            std::cerr << "ChannelSubscriber::InitChannel: handler is not set" << std::endl;
  110  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:102:    ChannelSubscriberMetrics GetMetrics() const {
  111  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:104:            return ChannelSubscriberMetrics();
  112  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:117:    /** @brief Returns the configured subscriber options. */
  113  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:118:    const ChannelSubscriberOptions &GetOptions() const {
  114  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:126:    ChannelSubscriberOptions options_;
  115  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_factory.hpp:24: * @brief Process-wide factory for DDS publishers and subscribers.
  116  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:16:#include <booster/robot/channel/channel_subscriber.hpp>
  117  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:173:    void EnsureTopicSubscribersLocked();
  118  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:198:    std::shared_ptr<booster::robot::ChannelSubscriber<booster_msgs::audio::AudioProgressTopic>>
  119  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:199:        progress_subscriber_;
  120  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:200:    std::shared_ptr<booster::robot::ChannelSubscriber<booster_msgs::audio::AudioEventTopic>>
  121  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:201:        event_subscriber_;
  122  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:202:    std::shared_ptr<booster::robot::ChannelSubscriber<booster_msgs::audio::AudioErrorTopic>>
  123  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:203:        error_subscriber_;
  124  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:204:    std::shared_ptr<booster::robot::ChannelSubscriber<booster_msgs::audio::BluetoothEventTopic>>
  125  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:205:        bluetooth_event_subscriber_;
  126  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/third_party/nlohmann_json/json.hpp:8671:    changed - we just simulate ungetting by modifying chars_read_total,
  127  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/third_party/nlohmann_json/json.hpp:22151:    /// @brief returns the maximum possible number of elements
  128  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:16: * @file Odometry.h
  129  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:23:#ifndef _FAST_DDS_GENERATED_NAV_MSGS_MSG_ODOMETRY_H_
  130  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:24:#define _FAST_DDS_GENERATED_NAV_MSGS_MSG_ODOMETRY_H_
  131  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:47:    Generated Odometry is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.
  132  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:68:#if defined(ODOMETRY_SOURCE)
  133  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:69:#define ODOMETRY_DllAPI __declspec(dllexport)
  134  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:71:#define ODOMETRY_DllAPI __declspec(dllimport)
  135  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:72:#endif  // ODOMETRY_SOURCE
  136  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:74:#define ODOMETRY_DllAPI
  137  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:77:#define ODOMETRY_DllAPI
  138  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:92: * @brief This class represents the structure Odometry defined by the user in
  139  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:94: * @ingroup Odometry
  140  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:96:class Odometry : public booster_eprosima::fastdds::dds::TopicDataType {
  141  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:100:   * @param x Reference to the object nav_msgs::msg::Odometry that will be
  142  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:103:  eProsima_user_DllExport Odometry(const Odometry& x);
  143  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:107:   * @param x Reference to the object nav_msgs::msg::Odometry that will be
  144  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:110:  eProsima_user_DllExport Odometry(Odometry&& x) noexcept;
  145  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:114:   * @param x Reference to the object nav_msgs::msg::Odometry that will be
  146  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:117:  eProsima_user_DllExport Odometry& operator=(const Odometry& x);
  147  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:121:   * @param x Reference to the object nav_msgs::msg::Odometry that will be
  148  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:124:  eProsima_user_DllExport Odometry& operator=(Odometry&& x) noexcept;
  149  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:128:   * @param x nav_msgs::msg::Odometry object to compare.
  150  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:130:  eProsima_user_DllExport bool operator==(const Odometry& x) const;
  151  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:134:   * @param x nav_msgs::msg::Odometry object to compare.
  152  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:136:  eProsima_user_DllExport bool operator!=(const Odometry& x) const;
  153  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:248:  typedef Odometry type;
  154  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:250:  eProsima_user_DllExport Odometry();
  155  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:252:  eProsima_user_DllExport ~Odometry() override;
  156  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:327:#endif  // _FAST_DDS_GENERATED_NAV_MSGS_MSG_ODOMETRY_H_
  157  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:16: * @file Odometer.h
  158  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ODOMETER_H_
  159  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ODOMETER_H_
  160  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:47:    Generated Odometer is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.
  161  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:64:#if defined(ODOMETER_SOURCE)
  162  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:65:#define ODOMETER_DllAPI __declspec(dllexport)
  163  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:67:#define ODOMETER_DllAPI __declspec(dllimport)
  164  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:68:#endif  // ODOMETER_SOURCE
  165  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:70:#define ODOMETER_DllAPI
  166  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:73:#define ODOMETER_DllAPI
  167  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:88: * @brief This class represents the structure Odometer defined by the user in
  168  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:90: * @ingroup Odometer
  169  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:92:class Odometer : public booster_eprosima::fastdds::dds::TopicDataType {
  170  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:96:   * @param x Reference to the object booster_interface::msg::Odometer that will
  171  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:99:  eProsima_user_DllExport Odometer(const Odometer& x);
  172  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:103:   * @param x Reference to the object booster_interface::msg::Odometer that will
  173  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:106:  eProsima_user_DllExport Odometer(Odometer&& x) noexcept;
  174  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:110:   * @param x Reference to the object booster_interface::msg::Odometer that will
  175  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:113:  eProsima_user_DllExport Odometer& operator=(const Odometer& x);
  176  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:117:   * @param x Reference to the object booster_interface::msg::Odometer that will
  177  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:120:  eProsima_user_DllExport Odometer& operator=(Odometer&& x) noexcept;
  178  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:124:   * @param x booster_interface::msg::Odometer object to compare.
  179  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:126:  eProsima_user_DllExport bool operator==(const Odometer& x) const;
  180  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:130:   * @param x booster_interface::msg::Odometer object to compare.
  181  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:132:  eProsima_user_DllExport bool operator!=(const Odometer& x) const;
  182  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:194:  typedef Odometer type;
  183  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:196:  eProsima_user_DllExport Odometer();
  184  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:198:  eProsima_user_DllExport ~Odometer() override;
  185  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:273:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ODOMETER_H_
  186  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:16: * @file RobotStates.h
  187  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATES_H_
  188  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATES_H_
  189  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:45:#include "RobotStates.h"
  190  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:49:    Generated RobotStates is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.
  191  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:66:#if defined(ROBOTSTATES_SOURCE)
  192  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:67:#define ROBOTSTATES_DllAPI __declspec(dllexport)
  193  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:69:#define ROBOTSTATES_DllAPI __declspec(dllimport)
  194  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:70:#endif  // ROBOTSTATES_SOURCE
  195  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:72:#define ROBOTSTATES_DllAPI
  196  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:75:#define ROBOTSTATES_DllAPI
  197  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:90: * @brief This class represents the structure RobotStatesMsg defined by the user
  198  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:92: * @ingroup RobotStates
  199  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:94:class RobotStatesMsg : public booster_eprosima::fastdds::dds::TopicDataType {
  200  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:98:   * @param x Reference to the object booster_interface::msg::RobotStatesMsg
  201  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:101:  eProsima_user_DllExport RobotStatesMsg(const RobotStatesMsg& x);
  202  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:105:   * @param x Reference to the object booster_interface::msg::RobotStatesMsg
  203  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:108:  eProsima_user_DllExport RobotStatesMsg(RobotStatesMsg&& x) noexcept;
  204  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:112:   * @param x Reference to the object booster_interface::msg::RobotStatesMsg
  205  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:115:  eProsima_user_DllExport RobotStatesMsg& operator=(const RobotStatesMsg& x);
  206  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:119:   * @param x Reference to the object booster_interface::msg::RobotStatesMsg
  207  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:122:  eProsima_user_DllExport RobotStatesMsg& operator=(
  208  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:123:      RobotStatesMsg&& x) noexcept;
  209  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:127:   * @param x booster_interface::msg::RobotStatesMsg object to compare.
  210  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:129:  eProsima_user_DllExport bool operator==(const RobotStatesMsg& x) const;
  211  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:133:   * @param x booster_interface::msg::RobotStatesMsg object to compare.
  212  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:135:  eProsima_user_DllExport bool operator!=(const RobotStatesMsg& x) const;
  213  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:206:  typedef RobotStatesMsg type;
  214  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:208:  eProsima_user_DllExport RobotStatesMsg();
  215  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:210:  eProsima_user_DllExport ~RobotStatesMsg() override;
  216  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:285:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATES_H_
  217  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:16: * @file FallDownState.h
  218  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_FALLDOWNSTATE_H_
  219  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_FALLDOWNSTATE_H_
  220  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:47:    Generated FallDownState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.
  221  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:64:#if defined(FALLDOWNSTATE_SOURCE)
  222  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:65:#define FALLDOWNSTATE_DllAPI __declspec(dllexport)
  223  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:67:#define FALLDOWNSTATE_DllAPI __declspec(dllimport)
  224  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:68:#endif  // FALLDOWNSTATE_SOURCE
  225  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:70:#define FALLDOWNSTATE_DllAPI
  226  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:73:#define FALLDOWNSTATE_DllAPI
  227  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:88: * @brief This class represents the enumeration FallDownStateType defined by the
  228  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:90: * @ingroup FallDownState
  229  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:92:enum FallDownStateType : uint32_t {
  230  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:100: * @brief This class represents the structure FallDownState defined by the user
  231  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:102: * @ingroup FallDownState
  232  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:104:class FallDownState : public booster_eprosima::fastdds::dds::TopicDataType {
  233  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:108:   * @param x Reference to the object booster_interface::msg::FallDownState that
  234  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:111:  eProsima_user_DllExport FallDownState(const FallDownState& x);
  235  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:115:   * @param x Reference to the object booster_interface::msg::FallDownState that
  236  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:118:  eProsima_user_DllExport FallDownState(FallDownState&& x) noexcept;
  237  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:122:   * @param x Reference to the object booster_interface::msg::FallDownState that
  238  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:125:  eProsima_user_DllExport FallDownState& operator=(const FallDownState& x);
  239  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:129:   * @param x Reference to the object booster_interface::msg::FallDownState that
  240  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:132:  eProsima_user_DllExport FallDownState& operator=(FallDownState&& x) noexcept;
  241  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:136:   * @param x booster_interface::msg::FallDownState object to compare.
  242  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:138:  eProsima_user_DllExport bool operator==(const FallDownState& x) const;
  243  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:142:   * @param x booster_interface::msg::FallDownState object to compare.
  244  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:144:  eProsima_user_DllExport bool operator!=(const FallDownState& x) const;
  245  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:151:      booster_interface::msg::FallDownStateType _fall_down_state);
  246  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:157:  eProsima_user_DllExport booster_interface::msg::FallDownStateType
  247  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:164:  eProsima_user_DllExport booster_interface::msg::FallDownStateType&
  248  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:187:  booster_interface::msg::FallDownStateType m_fall_down_state{
  249  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:192:  typedef FallDownState type;
  250  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:194:  eProsima_user_DllExport FallDownState();
  251  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:196:  eProsima_user_DllExport ~FallDownState() override;
  252  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:271:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_FALLDOWNSTATE_H_
  253  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:16: * @file ImuInfo.h
  254  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUINFO_H_
  255  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUINFO_H_
  256  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:47:    Generated ImuInfo is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.
  257  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:64:#if defined(IMUINFO_SOURCE)
  258  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:65:#define IMUINFO_DllAPI __declspec(dllexport)
  259  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:67:#define IMUINFO_DllAPI __declspec(dllimport)
  260  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:68:#endif  // IMUINFO_SOURCE
  261  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:70:#define IMUINFO_DllAPI
  262  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:73:#define IMUINFO_DllAPI
  263  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:88: * @brief This class represents the enumeration ImuModel defined by the user in
  264  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:90: * @ingroup ImuInfo
  265  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:92:enum ImuModel : uint32_t { IMU_MODEL_UNKNOWN, IMU_MODEL_HI13R4N };
  266  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:95: * @brief This class represents the structure ImuInfo defined by the user in the
  267  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:97: * @ingroup ImuInfo
  268  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:99:class ImuInfo : public booster_eprosima::fastdds::dds::TopicDataType {
  269  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:103:   * @param x Reference to the object booster_interface::msg::ImuInfo that will
  270  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:106:  eProsima_user_DllExport ImuInfo(const ImuInfo& x);
  271  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:110:   * @param x Reference to the object booster_interface::msg::ImuInfo that will
  272  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:113:  eProsima_user_DllExport ImuInfo(ImuInfo&& x) noexcept;
  273  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:117:   * @param x Reference to the object booster_interface::msg::ImuInfo that will
  274  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:120:  eProsima_user_DllExport ImuInfo& operator=(const ImuInfo& x);
  275  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:124:   * @param x Reference to the object booster_interface::msg::ImuInfo that will
  276  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:127:  eProsima_user_DllExport ImuInfo& operator=(ImuInfo&& x) noexcept;
  277  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:131:   * @param x booster_interface::msg::ImuInfo object to compare.
  278  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:133:  eProsima_user_DllExport bool operator==(const ImuInfo& x) const;
  279  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:137:   * @param x booster_interface::msg::ImuInfo object to compare.
  280  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:139:  eProsima_user_DllExport bool operator!=(const ImuInfo& x) const;
  281  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:212:  eProsima_user_DllExport void model(booster_interface::msg::ImuModel _model);
  282  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:218:  eProsima_user_DllExport booster_interface::msg::ImuModel model() const;
  283  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:224:  eProsima_user_DllExport booster_interface::msg::ImuModel& model();
  284  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:230:  booster_interface::msg::ImuModel m_model{
  285  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:231:      booster_interface::msg::IMU_MODEL_UNKNOWN};
  286  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:235:  typedef ImuInfo type;
  287  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:237:  eProsima_user_DllExport ImuInfo();
  288  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:239:  eProsima_user_DllExport ~ImuInfo() override;
  289  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:309:class ImuInfoList : public booster_eprosima::fastdds::dds::TopicDataType {
  290  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:313:   * @param x Reference to the object booster_interface::msg::ImuInfoList that
  291  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:316:  eProsima_user_DllExport ImuInfoList(const ImuInfoList& x);
  292  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:320:   * @param x Reference to the object booster_interface::msg::ImuInfoList that
  293  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:323:  eProsima_user_DllExport ImuInfoList(ImuInfoList&& x) noexcept;
  294  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:327:   * @param x Reference to the object booster_interface::msg::ImuInfoList that
  295  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:330:  eProsima_user_DllExport ImuInfoList& operator=(const ImuInfoList& x);
  296  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:334:   * @param x Reference to the object booster_interface::msg::ImuInfoList that
  297  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:337:  eProsima_user_DllExport ImuInfoList& operator=(ImuInfoList&& x) noexcept;
  298  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:341:   * @param x booster_interface::msg::ImuInfoList object to compare.
  299  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:343:  eProsima_user_DllExport bool operator==(const ImuInfoList& x) const;
  300  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:347:   * @param x booster_interface::msg::ImuInfoList object to compare.
  301  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:349:  eProsima_user_DllExport bool operator!=(const ImuInfoList& x) const;
  302  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:352:   * @brief This function copies the value in member imus
  303  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:353:   * @param _imus New value to be copied in member imus
  304  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:355:  eProsima_user_DllExport void imus(
  305  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:356:      const std::vector<booster_interface::msg::ImuInfo>& _imus);
  306  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:359:   * @brief This function moves the value in member imus
  307  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:360:   * @param _imus New value to be moved in member imus
  308  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:362:  eProsima_user_DllExport void imus(
  309  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:363:      std::vector<booster_interface::msg::ImuInfo>&& _imus);
  310  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:366:   * @brief This function returns a constant reference to member imus
  311  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:367:   * @return Constant reference to member imus
  312  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:369:  eProsima_user_DllExport const std::vector<booster_interface::msg::ImuInfo>&
  313  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:370:  imus() const;
  314  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:373:   * @brief This function returns a reference to member imus
  315  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:374:   * @return Reference to member imus
  316  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:376:  eProsima_user_DllExport std::vector<booster_interface::msg::ImuInfo>& imus();
  317  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:379:  std::vector<booster_interface::msg::ImuInfo> m_imus;
  318  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:383:  typedef ImuInfoList type;
  319  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:385:  eProsima_user_DllExport ImuInfoList();
  320  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:387:  eProsima_user_DllExport ~ImuInfoList() override;
  321  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:461:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUINFO_H_
  322  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:16: * @file RemoteControllerState.h
  323  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_REMOTECONTROLLERSTATE_H_
  324  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_REMOTECONTROLLERSTATE_H_
  325  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:47:    Generated RemoteControllerState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.
  326  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:64:#if defined(REMOTECONTROLLERSTATE_SOURCE)
  327  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:65:#define REMOTECONTROLLERSTATE_DllAPI __declspec(dllexport)
  328  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:67:#define REMOTECONTROLLERSTATE_DllAPI __declspec(dllimport)
  329  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:68:#endif  // REMOTECONTROLLERSTATE_SOURCE
  330  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:70:#define REMOTECONTROLLERSTATE_DllAPI
  331  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:73:#define REMOTECONTROLLERSTATE_DllAPI
  332  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:88: * @brief This class represents the structure RemoteControllerState defined by
  333  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:90: * @ingroup RemoteControllerState
  334  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:92:class RemoteControllerState : public booster_eprosima::fastdds::dds::TopicDataType {
  335  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:97:   * booster_interface::msg::RemoteControllerState that will be copied.
  336  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:99:  eProsima_user_DllExport RemoteControllerState(const RemoteControllerState& x);
  337  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:104:   * booster_interface::msg::RemoteControllerState that will be copied.
  338  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:106:  eProsima_user_DllExport RemoteControllerState(
  339  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:107:      RemoteControllerState&& x) noexcept;
  340  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:112:   * booster_interface::msg::RemoteControllerState that will be copied.
  341  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:114:  eProsima_user_DllExport RemoteControllerState& operator=(
  342  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:115:      const RemoteControllerState& x);
  343  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:120:   * booster_interface::msg::RemoteControllerState that will be copied.
  344  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:122:  eProsima_user_DllExport RemoteControllerState& operator=(
  345  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:123:      RemoteControllerState&& x) noexcept;
  346  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:127:   * @param x booster_interface::msg::RemoteControllerState object to compare.
  347  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:129:  eProsima_user_DllExport bool operator==(const RemoteControllerState& x) const;
  348  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:133:   * @param x booster_interface::msg::RemoteControllerState object to compare.
  349  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:135:  eProsima_user_DllExport bool operator!=(const RemoteControllerState& x) const;
  350  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:653:  typedef RemoteControllerState type;
  351  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:655:  eProsima_user_DllExport RemoteControllerState();
  352  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:657:  eProsima_user_DllExport ~RemoteControllerState() override;
  353  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:732:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_REMOTECONTROLLERSTATE_H_
  354  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:16: * @file RobotStatusDdsMsg.h
  355  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATUSDDSMSG_H_
  356  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATUSDDSMSG_H_
  357  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:47:    Generated RobotStatusDdsMsg is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.
  358  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:52:#include "RobotDdsBatteryStatus.h"
  359  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:53:#include "RobotDdsImuStatus.h"
  360  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:68:#if defined(ROBOTSTATUSDDSMSG_SOURCE)
  361  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:69:#define ROBOTSTATUSDDSMSG_DllAPI __declspec(dllexport)
  362  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:71:#define ROBOTSTATUSDDSMSG_DllAPI __declspec(dllimport)
  363  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:72:#endif  // ROBOTSTATUSDDSMSG_SOURCE
  364  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:74:#define ROBOTSTATUSDDSMSG_DllAPI
  365  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:77:#define ROBOTSTATUSDDSMSG_DllAPI
  366  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:92: * @brief This class represents the structure RobotStatusDdsMsg defined by the
  367  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:94: * @ingroup RobotStatusDdsMsg
  368  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:96:class RobotStatusDdsMsg : public booster_eprosima::fastdds::dds::TopicDataType {
  369  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:100:   * @param x Reference to the object booster_interface::msg::RobotStatusDdsMsg
  370  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:103:  eProsima_user_DllExport RobotStatusDdsMsg(const RobotStatusDdsMsg& x);
  371  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:107:   * @param x Reference to the object booster_interface::msg::RobotStatusDdsMsg
  372  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:110:  eProsima_user_DllExport RobotStatusDdsMsg(RobotStatusDdsMsg&& x) noexcept;
  373  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:114:   * @param x Reference to the object booster_interface::msg::RobotStatusDdsMsg
  374  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:117:  eProsima_user_DllExport RobotStatusDdsMsg& operator=(
  375  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:118:      const RobotStatusDdsMsg& x);
  376  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:122:   * @param x Reference to the object booster_interface::msg::RobotStatusDdsMsg
  377  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:125:  eProsima_user_DllExport RobotStatusDdsMsg& operator=(
  378  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:126:      RobotStatusDdsMsg&& x) noexcept;
  379  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:130:   * @param x booster_interface::msg::RobotStatusDdsMsg object to compare.
  380  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:132:  eProsima_user_DllExport bool operator==(const RobotStatusDdsMsg& x) const;
  381  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:136:   * @param x booster_interface::msg::RobotStatusDdsMsg object to compare.
  382  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:138:  eProsima_user_DllExport bool operator!=(const RobotStatusDdsMsg& x) const;
  383  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:172:   * @brief This function copies the value in member imu_vec
  384  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:173:   * @param _imu_vec New value to be copied in member imu_vec
  385  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:175:  eProsima_user_DllExport void imu_vec(
  386  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:176:      const std::vector<booster_interface::msg::RobotDdsImuStatus>& _imu_vec);
  387  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:179:   * @brief This function moves the value in member imu_vec
  388  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:180:   * @param _imu_vec New value to be moved in member imu_vec
  389  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:182:  eProsima_user_DllExport void imu_vec(
  390  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:183:      std::vector<booster_interface::msg::RobotDdsImuStatus>&& _imu_vec);
  391  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:186:   * @brief This function returns a constant reference to member imu_vec
  392  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:187:   * @return Constant reference to member imu_vec
  393  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:190:      std::vector<booster_interface::msg::RobotDdsImuStatus>&
  394  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:191:      imu_vec() const;
  395  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:194:   * @brief This function returns a reference to member imu_vec
  396  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:195:   * @return Reference to member imu_vec
  397  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:198:      std::vector<booster_interface::msg::RobotDdsImuStatus>&
  398  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:199:      imu_vec();
  399  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:202:   * @brief This function copies the value in member battery_vec
  400  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:203:   * @param _battery_vec New value to be copied in member battery_vec
  401  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:205:  eProsima_user_DllExport void battery_vec(
  402  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:206:      const std::vector<booster_interface::msg::RobotDdsBatteryStatus>&
  403  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:207:          _battery_vec);
  404  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:210:   * @brief This function moves the value in member battery_vec
  405  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:211:   * @param _battery_vec New value to be moved in member battery_vec
  406  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:213:  eProsima_user_DllExport void battery_vec(
  407  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:214:      std::vector<booster_interface::msg::RobotDdsBatteryStatus>&&
  408  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:215:          _battery_vec);
  409  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:218:   * @brief This function returns a constant reference to member battery_vec
  410  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:219:   * @return Constant reference to member battery_vec
  411  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:222:      std::vector<booster_interface::msg::RobotDdsBatteryStatus>&
  412  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:223:      battery_vec() const;
  413  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:226:   * @brief This function returns a reference to member battery_vec
  414  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:227:   * @return Reference to member battery_vec
  415  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:230:      std::vector<booster_interface::msg::RobotDdsBatteryStatus>&
  416  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:231:      battery_vec();
  417  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:235:  std::vector<booster_interface::msg::RobotDdsImuStatus> m_imu_vec;
  418  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:236:  std::vector<booster_interface::msg::RobotDdsBatteryStatus> m_battery_vec;
  419  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:239:  typedef RobotStatusDdsMsg type;
  420  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:241:  eProsima_user_DllExport RobotStatusDdsMsg();
  421  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:243:  eProsima_user_DllExport ~RobotStatusDdsMsg() override;
  422  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:318:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATUSDDSMSG_H_
  423  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:16: * @file BatteryState.h
  424  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_BATTERYSTATE_H_
  425  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_BATTERYSTATE_H_
  426  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:47:    Generated BatteryState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.
  427  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:64:#if defined(BATTERYSTATE_SOURCE)
  428  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:65:#define BATTERYSTATE_DllAPI __declspec(dllexport)
  429  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:67:#define BATTERYSTATE_DllAPI __declspec(dllimport)
  430  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:68:#endif  // BATTERYSTATE_SOURCE
  431  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:70:#define BATTERYSTATE_DllAPI
  432  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:73:#define BATTERYSTATE_DllAPI
  433  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:88: * @brief This class represents the structure BatteryState defined by the user
  434  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:90: * @ingroup BatteryState
  435  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:92:class BatteryState : public booster_eprosima::fastdds::dds::TopicDataType {
  436  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:96:   * @param x Reference to the object booster_interface::msg::BatteryState that
  437  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:99:  eProsima_user_DllExport BatteryState(const BatteryState& x);
  438  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:103:   * @param x Reference to the object booster_interface::msg::BatteryState that
  439  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:106:  eProsima_user_DllExport BatteryState(BatteryState&& x) noexcept;
  440  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:110:   * @param x Reference to the object booster_interface::msg::BatteryState that
  441  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:113:  eProsima_user_DllExport BatteryState& operator=(const BatteryState& x);
  442  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:117:   * @param x Reference to the object booster_interface::msg::BatteryState that
  443  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:120:  eProsima_user_DllExport BatteryState& operator=(BatteryState&& x) noexcept;
  444  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:124:   * @param x booster_interface::msg::BatteryState object to compare.
  445  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:126:  eProsima_user_DllExport bool operator==(const BatteryState& x) const;
  446  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:130:   * @param x booster_interface::msg::BatteryState object to compare.
  447  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:132:  eProsima_user_DllExport bool operator!=(const BatteryState& x) const;
  448  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:213:  typedef BatteryState type;
  449  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:215:  eProsima_user_DllExport BatteryState();
  450  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:217:  eProsima_user_DllExport ~BatteryState() override;
  451  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:292:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_BATTERYSTATE_H_
  452  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:16: * @file RobotDdsImuStatus.h
  453  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSIMUSTATUS_H_
  454  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSIMUSTATUS_H_
  455  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:47:    Generated RobotDdsImuStatus is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.
  456  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:64:#if defined(ROBOTDDSIMUSTATUS_SOURCE)
  457  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:65:#define ROBOTDDSIMUSTATUS_DllAPI __declspec(dllexport)
  458  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:67:#define ROBOTDDSIMUSTATUS_DllAPI __declspec(dllimport)
  459  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:68:#endif  // ROBOTDDSIMUSTATUS_SOURCE
  460  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:70:#define ROBOTDDSIMUSTATUS_DllAPI
  461  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:73:#define ROBOTDDSIMUSTATUS_DllAPI
  462  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:88: * @brief This class represents the structure RobotDdsImuStatus defined by the
  463  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:90: * @ingroup RobotDdsImuStatus
  464  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:92:class RobotDdsImuStatus : public booster_eprosima::fastdds::dds::TopicDataType {
  465  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:96:   * @param x Reference to the object booster_interface::msg::RobotDdsImuStatus
  466  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:99:  eProsima_user_DllExport RobotDdsImuStatus(const RobotDdsImuStatus& x);
  467  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:103:   * @param x Reference to the object booster_interface::msg::RobotDdsImuStatus
  468  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:106:  eProsima_user_DllExport RobotDdsImuStatus(RobotDdsImuStatus&& x) noexcept;
  469  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:110:   * @param x Reference to the object booster_interface::msg::RobotDdsImuStatus
  470  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:113:  eProsima_user_DllExport RobotDdsImuStatus& operator=(
  471  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:114:      const RobotDdsImuStatus& x);
  472  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:118:   * @param x Reference to the object booster_interface::msg::RobotDdsImuStatus
  473  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:121:  eProsima_user_DllExport RobotDdsImuStatus& operator=(
  474  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:122:      RobotDdsImuStatus&& x) noexcept;
  475  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:126:   * @param x booster_interface::msg::RobotDdsImuStatus object to compare.
  476  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:128:  eProsima_user_DllExport bool operator==(const RobotDdsImuStatus& x) const;
  477  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:132:   * @param x booster_interface::msg::RobotDdsImuStatus object to compare.
  478  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:134:  eProsima_user_DllExport bool operator!=(const RobotDdsImuStatus& x) const;
  479  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:221:  typedef RobotDdsImuStatus type;
  480  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:223:  eProsima_user_DllExport RobotDdsImuStatus();
  481  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:225:  eProsima_user_DllExport ~RobotDdsImuStatus() override;
  482  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:300:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSIMUSTATUS_H_
  483  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:16: * @file RobotDdsBatteryStatus.h
  484  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSBATTERYSTATUS_H_
  485  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSBATTERYSTATUS_H_
  486  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:47:    Generated RobotDdsBatteryStatus is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.
  487  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:64:#if defined(ROBOTDDSBATTERYSTATUS_SOURCE)
  488  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:65:#define ROBOTDDSBATTERYSTATUS_DllAPI __declspec(dllexport)
  489  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:67:#define ROBOTDDSBATTERYSTATUS_DllAPI __declspec(dllimport)
  490  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:68:#endif  // ROBOTDDSBATTERYSTATUS_SOURCE
  491  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:70:#define ROBOTDDSBATTERYSTATUS_DllAPI
  492  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:73:#define ROBOTDDSBATTERYSTATUS_DllAPI
  493  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:88: * @brief This class represents the structure RobotDdsBatteryStatus defined by
  494  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:90: * @ingroup RobotDdsBatteryStatus
  495  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:92:class RobotDdsBatteryStatus : public booster_eprosima::fastdds::dds::TopicDataType {
  496  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:97:   * booster_interface::msg::RobotDdsBatteryStatus that will be copied.
  497  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:99:  eProsima_user_DllExport RobotDdsBatteryStatus(const RobotDdsBatteryStatus& x);
  498  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:104:   * booster_interface::msg::RobotDdsBatteryStatus that will be copied.
  499  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:106:  eProsima_user_DllExport RobotDdsBatteryStatus(
  500  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:107:      RobotDdsBatteryStatus&& x) noexcept;
  501  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:112:   * booster_interface::msg::RobotDdsBatteryStatus that will be copied.
  502  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:114:  eProsima_user_DllExport RobotDdsBatteryStatus& operator=(
  503  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:115:      const RobotDdsBatteryStatus& x);
  504  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:120:   * booster_interface::msg::RobotDdsBatteryStatus that will be copied.
  505  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:122:  eProsima_user_DllExport RobotDdsBatteryStatus& operator=(
  506  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:123:      RobotDdsBatteryStatus&& x) noexcept;
  507  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:127:   * @param x booster_interface::msg::RobotDdsBatteryStatus object to compare.
  508  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:129:  eProsima_user_DllExport bool operator==(const RobotDdsBatteryStatus& x) const;
  509  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:133:   * @param x booster_interface::msg::RobotDdsBatteryStatus object to compare.
  510  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:135:  eProsima_user_DllExport bool operator!=(const RobotDdsBatteryStatus& x) const;
  511  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:260:  typedef RobotDdsBatteryStatus type;
  512  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:262:  eProsima_user_DllExport RobotDdsBatteryStatus();
  513  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:264:  eProsima_user_DllExport ~RobotDdsBatteryStatus() override;
  514  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:339:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSBATTERYSTATUS_H_
  515  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:52:#include "ImuState.h"
  516  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:53:#include "MotorState.h"
  517  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:138:   * @brief This function copies the value in member imu_state
  518  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:139:   * @param _imu_state New value to be copied in member imu_state
  519  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:141:  eProsima_user_DllExport void imu_state(
  520  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:142:      const booster_interface::msg::ImuState& _imu_state);
  521  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:145:   * @brief This function moves the value in member imu_state
  522  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:146:   * @param _imu_state New value to be moved in member imu_state
  523  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:148:  eProsima_user_DllExport void imu_state(
  524  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:149:      booster_interface::msg::ImuState&& _imu_state);
  525  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:152:   * @brief This function returns a constant reference to member imu_state
  526  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:153:   * @return Constant reference to member imu_state
  527  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:155:  eProsima_user_DllExport const booster_interface::msg::ImuState& imu_state()
  528  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:159:   * @brief This function returns a reference to member imu_state
  529  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:160:   * @return Reference to member imu_state
  530  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:162:  eProsima_user_DllExport booster_interface::msg::ImuState& imu_state();
  531  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:170:      const std::vector<booster_interface::msg::MotorState>&
  532  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:179:      std::vector<booster_interface::msg::MotorState>&& _motor_state_parallel);
  533  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:186:  eProsima_user_DllExport const std::vector<booster_interface::msg::MotorState>&
  534  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:193:  eProsima_user_DllExport std::vector<booster_interface::msg::MotorState>&
  535  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:202:      const std::vector<booster_interface::msg::MotorState>&
  536  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:211:      std::vector<booster_interface::msg::MotorState>&& _motor_state_serial);
  537  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:218:  eProsima_user_DllExport const std::vector<booster_interface::msg::MotorState>&
  538  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:225:  eProsima_user_DllExport std::vector<booster_interface::msg::MotorState>&
  539  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:229:  booster_interface::msg::ImuState m_imu_state;
  540  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:230:  std::vector<booster_interface::msg::MotorState> m_motor_state_parallel;
  541  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:231:  std::vector<booster_interface::msg::MotorState> m_motor_state_serial;
  542  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:16: * @file MotorState.h
  543  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_MOTORSTATE_H_
  544  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_MOTORSTATE_H_
  545  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:47:    Generated MotorState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.
  546  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:64:#if defined(MOTORSTATE_SOURCE)
  547  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:65:#define MOTORSTATE_DllAPI __declspec(dllexport)
  548  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:67:#define MOTORSTATE_DllAPI __declspec(dllimport)
  549  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:68:#endif  // MOTORSTATE_SOURCE
  550  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:70:#define MOTORSTATE_DllAPI
  551  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:73:#define MOTORSTATE_DllAPI
  552  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:88: * @brief This class represents the structure MotorState defined by the user in
  553  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:90: * @ingroup MotorState
  554  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:92:class MotorState : public booster_eprosima::fastdds::dds::TopicDataType {
  555  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:96:   * @param x Reference to the object booster_interface::msg::MotorState that
  556  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:99:  eProsima_user_DllExport MotorState(const MotorState& x);
  557  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:103:   * @param x Reference to the object booster_interface::msg::MotorState that
  558  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:106:  eProsima_user_DllExport MotorState(MotorState&& x) noexcept;
  559  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:110:   * @param x Reference to the object booster_interface::msg::MotorState that
  560  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:113:  eProsima_user_DllExport MotorState& operator=(const MotorState& x);
  561  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:117:   * @param x Reference to the object booster_interface::msg::MotorState that
  562  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:120:  eProsima_user_DllExport MotorState& operator=(MotorState&& x) noexcept;
  563  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:124:   * @param x booster_interface::msg::MotorState object to compare.
  564  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:126:  eProsima_user_DllExport bool operator==(const MotorState& x) const;
  565  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:130:   * @param x booster_interface::msg::MotorState object to compare.
  566  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:132:  eProsima_user_DllExport bool operator!=(const MotorState& x) const;
  567  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:295:  typedef MotorState type;
  568  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:297:  eProsima_user_DllExport MotorState();
  569  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:299:  eProsima_user_DllExport ~MotorState() override;
  570  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:374:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_MOTORSTATE_H_
  571  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:16: * @file ImuState.h
  572  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUSTATE_H_
  573  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUSTATE_H_
  574  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:47:    Generated ImuState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.
  575  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:64:#if defined(IMUSTATE_SOURCE)
  576  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:65:#define IMUSTATE_DllAPI __declspec(dllexport)
  577  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:67:#define IMUSTATE_DllAPI __declspec(dllimport)
  578  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:68:#endif  // IMUSTATE_SOURCE
  579  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:70:#define IMUSTATE_DllAPI
  580  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:73:#define IMUSTATE_DllAPI
  581  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:88: * @brief This class represents the structure ImuState defined by the user in
  582  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:90: * @ingroup ImuState
  583  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:92:class ImuState : public booster_eprosima::fastdds::dds::TopicDataType {
  584  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:96:   * @param x Reference to the object booster_interface::msg::ImuState that will
  585  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:99:  eProsima_user_DllExport ImuState(const ImuState& x);
  586  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:103:   * @param x Reference to the object booster_interface::msg::ImuState that will
  587  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:106:  eProsima_user_DllExport ImuState(ImuState&& x) noexcept;
  588  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:110:   * @param x Reference to the object booster_interface::msg::ImuState that will
  589  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:113:  eProsima_user_DllExport ImuState& operator=(const ImuState& x);
  590  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:117:   * @param x Reference to the object booster_interface::msg::ImuState that will
  591  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:120:  eProsima_user_DllExport ImuState& operator=(ImuState&& x) noexcept;
  592  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:124:   * @param x booster_interface::msg::ImuState object to compare.
  593  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:126:  eProsima_user_DllExport bool operator==(const ImuState& x) const;
  594  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:130:   * @param x booster_interface::msg::ImuState object to compare.
  595  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:132:  eProsima_user_DllExport bool operator!=(const ImuState& x) const;
  596  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:212:  typedef ImuState type;
  597  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:214:  eProsima_user_DllExport ImuState();
  598  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:216:  eProsima_user_DllExport ~ImuState() override;
  599  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:291:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUSTATE_H_
  600  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:16: * @file JointState.h
  601  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:23:#ifndef _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_JOINTSTATE_H_
  602  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:24:#define _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_JOINTSTATE_H_
  603  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:47:    Generated JointState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.
  604  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:66:#if defined(JOINTSTATE_SOURCE)
  605  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:67:#define JOINTSTATE_DllAPI __declspec(dllexport)
  606  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:69:#define JOINTSTATE_DllAPI __declspec(dllimport)
  607  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:70:#endif  // JOINTSTATE_SOURCE
  608  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:72:#define JOINTSTATE_DllAPI
  609  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:75:#define JOINTSTATE_DllAPI
  610  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:90: * @brief This class represents the structure JointState defined by the user in
  611  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:92: * @ingroup JointState
  612  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:94:class JointState : public booster_eprosima::fastdds::dds::TopicDataType {
  613  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:98:   * @param x Reference to the object sensor_msgs::msg::JointState that will be
  614  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:101:  eProsima_user_DllExport JointState(const JointState& x);
  615  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:105:   * @param x Reference to the object sensor_msgs::msg::JointState that will be
  616  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:108:  eProsima_user_DllExport JointState(JointState&& x) noexcept;
  617  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:112:   * @param x Reference to the object sensor_msgs::msg::JointState that will be
  618  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:115:  eProsima_user_DllExport JointState& operator=(const JointState& x);
  619  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:119:   * @param x Reference to the object sensor_msgs::msg::JointState that will be
  620  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:122:  eProsima_user_DllExport JointState& operator=(JointState&& x) noexcept;
  621  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:126:   * @param x sensor_msgs::msg::JointState object to compare.
  622  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:128:  eProsima_user_DllExport bool operator==(const JointState& x) const;
  623  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:132:   * @param x sensor_msgs::msg::JointState object to compare.
  624  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:134:  eProsima_user_DllExport bool operator!=(const JointState& x) const;
  625  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:264:  typedef JointState type;
  626  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:266:  eProsima_user_DllExport JointState();
  627  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:268:  eProsima_user_DllExport ~JointState() override;
  628  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:343:#endif  // _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_JOINTSTATE_H_
  629  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:16: * @file Imu.h
  630  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:23:#ifndef _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_IMU_H_
  631  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:24:#define _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_IMU_H_
  632  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:47:    Generated Imu is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.
  633  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:68:#if defined(IMU_SOURCE)
  634  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:69:#define IMU_DllAPI __declspec(dllexport)
  635  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:71:#define IMU_DllAPI __declspec(dllimport)
  636  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:72:#endif  // IMU_SOURCE
  637  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:74:#define IMU_DllAPI
  638  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:77:#define IMU_DllAPI
  639  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:94: * @brief This class represents the structure Imu defined by the user in the IDL
  640  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:96: * @ingroup Imu
  641  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:98:class Imu : public booster_eprosima::fastdds::dds::TopicDataType {
  642  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:102:   * @param x Reference to the object sensor_msgs::msg::Imu that will be copied.
  643  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:104:  eProsima_user_DllExport Imu(const Imu& x);
  644  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:108:   * @param x Reference to the object sensor_msgs::msg::Imu that will be copied.
  645  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:110:  eProsima_user_DllExport Imu(Imu&& x) noexcept;
  646  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:114:   * @param x Reference to the object sensor_msgs::msg::Imu that will be copied.
  647  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:116:  eProsima_user_DllExport Imu& operator=(const Imu& x);
  648  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:120:   * @param x Reference to the object sensor_msgs::msg::Imu that will be copied.
  649  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:122:  eProsima_user_DllExport Imu& operator=(Imu&& x) noexcept;
  650  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:126:   * @param x sensor_msgs::msg::Imu object to compare.
  651  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:128:  eProsima_user_DllExport bool operator==(const Imu& x) const;
  652  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:132:   * @param x sensor_msgs::msg::Imu object to compare.
  653  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:134:  eProsima_user_DllExport bool operator!=(const Imu& x) const;
  654  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:351:  typedef Imu type;
  655  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:353:  eProsima_user_DllExport Imu();
  656  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:355:  eProsima_user_DllExport ~Imu() override;
  657  /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:430:#endif  // _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_IMU_H_
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:29:#include &lt;booster_fastdds/fastdds/dds/subscriber/Subscriber.hpp&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp to 29:#include &lt;booster_fastdds/fastdds/dds/subscriber/Subscriber.hpp&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:30:#include &lt;booster_fastdds/fastdds/dds/subscriber/DataReader.hpp&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp to 30:#include &lt;booster_fastdds/fastdds/dds/subscriber/DataReader.hpp&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:31:#include &lt;booster_fastdds/fastdds/dds/subscriber/DataReaderListener.hpp&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp to 31:#include &lt;booster_fastdds/fastdds/dds/subscriber/DataReaderListener.hpp&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:32:#include &lt;booster_fastdds/fastdds/dds/subscriber/SampleInfo.hpp&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp to 32:#include &lt;booster_fastdds/fastdds/dds/subscriber/SampleInfo.hpp&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:33:#include &lt;booster_fastdds/fastdds/dds/subscriber/qos/DataReaderQos.hpp&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp to 33:#include &lt;booster_fastdds/fastdds/dds/subscriber/qos/DataReaderQos.hpp&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:34:#include &lt;booster_fastdds/fastdds/dds/subscriber/qos/SubscriberQos.hpp&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp to 34:#include &lt;booster_fastdds/fastdds/dds/subscriber/qos/SubscriberQos.hpp&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:65:using DdsSubscriber = booster_eprosima::fastdds::dds::Subscriber; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp to 65:using DdsSubscriber = booster_eprosima::fastdds::dds::Subscriber;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:66:using DdsSubscriberPtr = std::shared_ptr&lt;DdsSubscriber&gt;; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp to 66:using DdsSubscriberPtr = std::shared_ptr&lt;DdsSubscriber&gt;;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:78:using DdsSubscriberQos = booster_eprosima::fastdds::dds::SubscriberQos; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp to 78:using DdsSubscriberQos = booster_eprosima::fastdds::dds::SubscriberQos;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp:96:    // 0 means unbounded. Generic subscribers use a bounded queue by default. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_entity.hpp to 96: // 0 means unbounded. Generic subscribers use a bounded queue by default.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_factory_model.hpp:28:        subscriber_-&gt;delete_datareader(subscriber_-&gt;lookup_datareader(channel_name.c_str())); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_factory_model.hpp to 28: subscriber_-&gt;delete_datareader(subscriber_-&gt;lookup_datareader(channel_name.c_str()));. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_factory_model.hpp:98:        topic_channel-&gt;SetReader(subscriber_, reader_qos, cb, executor_options); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_factory_model.hpp to 98: topic_channel-&gt;SetReader(subscriber_, reader_qos, cb, executor_options);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_factory_model.hpp:104:    DdsSubscriberPtr subscriber_; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_factory_model.hpp to 104: DdsSubscriberPtr subscriber_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_factory_model.hpp:111:    DdsSubscriberQos subscriber_qos_; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_factory_model.hpp to 111: DdsSubscriberQos subscriber_qos_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_topic_channel.hpp:37:        const DdsSubscriberPtr &subscriber, | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_topic_channel.hpp to 37: const DdsSubscriberPtr &subscriber,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_topic_channel.hpp:41:        if (subscriber == nullptr \|\| topic_ == nullptr) { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_topic_channel.hpp to 41: if (subscriber == nullptr \|\| topic_ == nullptr) {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_topic_channel.hpp:42:            std::cerr &lt;&lt; "Failed to create reader: subscriber or topic is not initialized." &lt;&lt; std::endl; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_topic_channel.hpp to 42: std::cerr &lt;&lt; "Failed to create reader: subscriber or topic is not initialized." &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_topic_channel.hpp:49:            subscriber-&gt;create_datareader(topic_.get(), qos, listener_.get()), | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/common/dds/dds_topic_channel.hpp to 49: subscriber-&gt;create_datareader(topic_.get(), qos, listener_.get()),. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info.hpp:16:// Unified JSON-backed device / catalog info (IMU sensors, hands, robot model, and | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info.hpp to 16:// Unified JSON-backed device / catalog info (IMU sensors, hands, robot model, and. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp:5: * ImuInfoList, HandList, RobotModel, CameraList, Camera. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp to 5: * ImuInfoList, HandList, RobotModel, CameraList, Camera.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp:9:#include &lt;booster/idl/b1/ImuInfo.h&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp to 9:#include &lt;booster/idl/b1/ImuInfo.h&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp:18: * Fill ImuInfoList from DeviceInfo when kind_ is kSensors (GetSensors RPC body in json_). | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp to 18: * Fill ImuInfoList from DeviceInfo when kind_ is kSensors (GetSensors RPC body in json_).. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp:19: * Otherwise clears imu_list. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp to 19: * Otherwise clears imu_list.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp:21:/** @brief Converts sensor DeviceInfo to ImuInfoList, clearing on kind mismatch. */ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp to 21:/** @brief Converts sensor DeviceInfo to ImuInfoList, clearing on kind mismatch. */. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp:22:void ImuInfoListFromDeviceInfo(booster_interface::msg::ImuInfoList &imu_list, | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/common/device_info_parser.hpp to 22:void ImuInfoListFromDeviceInfo(booster_interface::msg::ImuInfoList &imu_list,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_server.hpp:7:#include &lt;booster/robot/channel/channel_subscriber.hpp&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_server.hpp to 7:#include &lt;booster/robot/channel/channel_subscriber.hpp&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_server.hpp:43:    std::shared_ptr&lt;ChannelSubscriber&lt;booster_msgs::msg::RpcReqMsg&gt;&gt; channel_subscriber_; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_server.hpp to 43: std::shared_ptr&lt;ChannelSubscriber&lt;booster_msgs::msg::RpcReqMsg&gt;&gt; channel_subscriber_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_client.hpp:14:#include &lt;booster/robot/channel/channel_subscriber.hpp&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_client.hpp to 14:#include &lt;booster/robot/channel/channel_subscriber.hpp&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_client.hpp:69:    std::shared_ptr&lt;ChannelSubscriber&lt;booster_msgs::msg::RpcRespMsg&gt;&gt; channel_subscriber_; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/rpc/rpc_client.hpp to 69: std::shared_ptr&lt;ChannelSubscriber&lt;booster_msgs::msg::RpcRespMsg&gt;&gt; channel_subscriber_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp:62:     * @param timeout_ms Maximum wait duration in milliseconds. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp to 62: * @param timeout_ms Maximum wait duration in milliseconds.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp:207:     * @brief Query IMU devices (static catalog from robot_config). RPC JSON uses field "imus". | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp to 207: * @brief Query IMU devices (static catalog from robot_config). RPC JSON uses field "imus".. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp:208:     * @param[out] info kind_ is kSensors; json_ holds RPC body. Use booster::robot::ImuInfoListFromDeviceInfo(list, info) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp to 208: * @param[out] info kind_ is kSensors; json_ holds RPC body. Use booster::robot::ImuInfoListFromDeviceInfo(list, info). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp:787:     * @brief Reset the robot's odometry | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp to 787: * @brief Reset the robot's odometry. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp:790:    int32_t ResetOdometry() { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp to 790: int32_t ResetOdometry() {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp:791:        return SendApiRequest(LocoApiId::kResetOdometry, ""); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_client.hpp to 791: return SendApiRequest(LocoApiId::kResetOdometry, "");. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:15:#include &lt;booster/idl/b1/Odometer.h&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 15:#include &lt;booster/idl/b1/Odometer.h&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:19:#include &lt;booster/robot/channel/channel_subscriber.hpp&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 19:#include &lt;booster/robot/channel/channel_subscriber.hpp&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:28: * @brief Blocking planar-position helper built on B1LocoClient and odometry. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 28: * @brief Blocking planar-position helper built on B1LocoClient and odometry.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:34: * The controller subscribes to kTopicOdometerState and repeatedly streams | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 34: * The controller subscribes to kTopicOdometerState and repeatedly streams. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:36: * for odometry, resets the odometry origin, and may block for several seconds. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 36: * for odometry, resets the odometry origin, and may block for several seconds.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:37: * Translation methods use the reset odometry frame; they do not provide path | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 37: * Translation methods use the reset odometry frame; they do not provide path. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:48:     * @brief Initializes transport, odometry tracking, and the locomotion client. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 48: * @brief Initializes transport, odometry tracking, and the locomotion client.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:50:     * The constructor waits up to five seconds for odometry, then retries | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 50: * The constructor waits up to five seconds for odometry, then retries. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:51:     * ResetOdometry() up to five times. A reset failure is logged but does not | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 51: * ResetOdometry() up to five times. A reset failure is logged but does not. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:56:     * @throws std::runtime_error If no odometry message is received within | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 56: * @throws std::runtime_error If no odometry message is received within. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:69:            if (!RetryApiCall([this]() { return client_.ResetOdometry(); }, | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 69: if (!RetryApiCall([this]() { return client_.ResetOdometry(); },. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:70:                              "ResetOdometry", | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 70: "ResetOdometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:73:                std::cerr &lt;&lt; "[ERROR] ResetOdometry failed after retries." | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 73: std::cerr &lt;&lt; "[ERROR] ResetOdometry failed after retries.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:84:    /** @brief Stops motion and closes the odometry subscriber. */ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 84: /** @brief Stops motion and closes the odometry subscriber. */. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:102:     * @brief Moves to an absolute point in the current odometry frame. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 102: * @brief Moves to an absolute point in the current odometry frame.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:110:     * @param vel Positive maximum planar speed in metres per second. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 110: * @param vel Positive maximum planar speed in metres per second.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:112:     * raised while reading odometry or sending commands. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 112: * raised while reading odometry or sending commands.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:114:     * blocked robot, or stale-but-readable odometry can prevent it from | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 114: * blocked robot, or stale-but-readable odometry can prevent it from. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:190:     * @brief Moves by an offset from the current odometry position. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 190: * @brief Moves by an offset from the current odometry position.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:192:     * The offset is added in odometry-frame axes, not rotated by the robot's | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 192: * The offset is added in odometry-frame axes, not rotated by the robot's. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:195:     * @param dx X offset in metres in the odometry frame. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 195: * @param dx X offset in metres in the odometry frame.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:196:     * @param dy Y offset in metres in the odometry frame. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 196: * @param dy Y offset in metres in the odometry frame.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:197:     * @param vel Positive maximum planar speed in metres per second. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 197: * @param vel Positive maximum planar speed in metres per second.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:210:     * Rotation is measured by integrating wrapped odometry-yaw changes, which | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 210: * Rotation is measured by integrating wrapped odometry-yaw changes, which. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:267:     * @brief Stops the robot and releases the odometry subscription. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 267: * @brief Stops the robot and releases the odometry subscription.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:286:            channel_subscriber_( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 286: channel_subscriber_(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:287:                kTopicOdometerState, | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 287: kTopicOdometerState,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:292:            channel_subscriber_.InitChannel(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 292: channel_subscriber_.InitChannel();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:296:            channel_subscriber_.CloseChannel(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 296: channel_subscriber_.CloseChannel();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:311:            const auto *odom = | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 311: const auto *odom =. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:312:                static_cast&lt;const booster_interface::msg::Odometer *&gt;(msg); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 312: static_cast&lt;const booster_interface::msg::Odometer *&gt;(msg);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:314:            x_ = odom-&gt;x(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 314: x_ = odom-&gt;x();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:315:            y_ = odom-&gt;y(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 315: y_ = odom-&gt;y();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:316:            theta_ = odom-&gt;theta(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 316: theta_ = odom-&gt;theta();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:326:        ChannelSubscriber&lt;booster_interface::msg::Odometer&gt; channel_subscriber_; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 326: ChannelSubscriber&lt;booster_interface::msg::Odometer&gt; channel_subscriber_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp:371:                throw std::runtime_error("Odometer not responding."); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/move_controller.hpp to 371: throw std::runtime_error("Odometer not responding.");. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:33:static const std::string kTopicFallDown = "rt/fall_down"; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp to 33:static const std::string kTopicFallDown = "rt/fall_down";. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:35:/** @brief Planar odometry topic used by MoveController. @note Supported model: K1 \| T1 \| T2 */ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp to 35:/** @brief Planar odometry topic used by MoveController. @note Supported model: K1 \| T1 \| T2 */. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:36:static const std::string kTopicOdometerState = "rt/odometer_state"; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp to 36:static const std::string kTopicOdometerState = "rt/odometer_state";. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:55:static const std::string kTopicRobotStates = "rt/robot_states"; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp to 55:static const std::string kTopicRobotStates = "rt/robot_states";. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:95: * @brief ROS-compatible odometry topic. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp to 95: * @brief ROS-compatible odometry topic.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:99:static const std::string kTopicRosOdometer = "rt/odom"; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp to 99:static const std::string kTopicRosOdometer = "rt/odom";. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:102: * @brief ROS-compatible IMU topic. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp to 102: * @brief ROS-compatible IMU topic.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:106:static const std::string kTopicRosImu = "rt/imu/data"; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp to 106:static const std::string kTopicRosImu = "rt/imu/data";. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:113:static const std::string kTopicRosJointStates = "rt/joint_states"; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp to 113:static const std::string kTopicRosJointStates = "rt/joint_states";. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp:247:enum RemoteControllerEvent { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_api_const.hpp to 247:enum RemoteControllerEvent {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_api.hpp:115:    kResetOdometry = 2031,                    ///&lt; Reset the robot odometry origin. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_api.hpp to 115: kResetOdometry = 2031, ///&lt; Reset the robot odometry origin.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_api.hpp:128:    kGetSensors = 2044,                       ///&lt; Query the configured IMU sensor catalog. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/b1_loco_api.hpp to 128: kGetSensors = 2044, ///&lt; Query the configured IMU sensor catalog.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp:21:#include &lt;booster/robot/channel/channel_subscriber.hpp&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp to 21:#include &lt;booster/robot/channel/channel_subscriber.hpp&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp:57: * Construction enables B1LocoClient::UpperBodyCustomControl() and subscribes | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp to 57: * Construction enables B1LocoClient::UpperBodyCustomControl() and subscribes. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp:281:            channel_subscriber_( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp to 281: channel_subscriber_(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp:287:            channel_subscriber_.InitChannel(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp to 287: channel_subscriber_.InitChannel();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp:291:            channel_subscriber_.CloseChannel(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp to 291: channel_subscriber_.CloseChannel();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp:329:        ChannelSubscriber&lt;booster_interface::msg::LowState&gt; channel_subscriber_; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/b1/arm_controller.hpp to 329: ChannelSubscriber&lt;booster_interface::msg::LowState&gt; channel_subscriber_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:1:#ifndef __BOOSTER_ROBOTICS_SDK_CHANNEL_SUBSCRIBER_HPP__ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 1:#ifndef __BOOSTER_ROBOTICS_SDK_CHANNEL_SUBSCRIBER_HPP__. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:2:#define __BOOSTER_ROBOTICS_SDK_CHANNEL_SUBSCRIBER_HPP__ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 2:#define __BOOSTER_ROBOTICS_SDK_CHANNEL_SUBSCRIBER_HPP__. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:13:using ChannelSubscriberOverflowPolicy = common::DdsExecutorOverflowPolicy; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 13:using ChannelSubscriberOverflowPolicy = common::DdsExecutorOverflowPolicy;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:15:using ChannelSubscriberMetrics = common::DdsReaderExecutorMetrics; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 15:using ChannelSubscriberMetrics = common::DdsReaderExecutorMetrics;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:17:/** @brief Reliability and callback queue options for a subscriber. */ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 17:/** @brief Reliability and callback queue options for a subscriber. */. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:18:struct ChannelSubscriberOptions { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 18:struct ChannelSubscriberOptions {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:23:/** @brief Typed DDS subscriber wrapper. */ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 23:/** @brief Typed DDS subscriber wrapper. */. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:25:class ChannelSubscriber { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 25:class ChannelSubscriber {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:27:    /** @brief Creates a subscriber with optional reliability. */ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 27: /** @brief Creates a subscriber with optional reliability. */. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:28:    explicit ChannelSubscriber(const std::string &channel_name, bool reliable = false) : | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 28: explicit ChannelSubscriber(const std::string &channel_name, bool reliable = false) :. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:33:    /** @brief Creates a subscriber with explicit executor options. */ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 33: /** @brief Creates a subscriber with explicit executor options. */. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:34:    explicit ChannelSubscriber( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 34: explicit ChannelSubscriber(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:36:        const ChannelSubscriberOptions &options) : | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 36: const ChannelSubscriberOptions &options) :. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:44:    /** @brief Creates a subscriber and callback with optional reliability. */ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 44: /** @brief Creates a subscriber and callback with optional reliability. */. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:45:    explicit ChannelSubscriber(const std::string &channel_name, | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 45: explicit ChannelSubscriber(const std::string &channel_name,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:56:    /** @brief Creates a subscriber, callback and executor options. */ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 56: /** @brief Creates a subscriber, callback and executor options. */. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:57:    explicit ChannelSubscriber( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 57: explicit ChannelSubscriber(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:60:        const ChannelSubscriberOptions &options) : | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 60: const ChannelSubscriberOptions &options) :. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:75:            std::cout &lt;&lt; "ChannelSubscriber::InitChannel: setting reliability: " | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 75: std::cout &lt;&lt; "ChannelSubscriber::InitChannel: setting reliability: ". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:84:            std::cerr &lt;&lt; "ChannelSubscriber::InitChannel: handler is not set" &lt;&lt; std::endl; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 84: std::cerr &lt;&lt; "ChannelSubscriber::InitChannel: handler is not set" &lt;&lt; std::endl;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:102:    ChannelSubscriberMetrics GetMetrics() const { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 102: ChannelSubscriberMetrics GetMetrics() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:104:            return ChannelSubscriberMetrics(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 104: return ChannelSubscriberMetrics();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:117:    /** @brief Returns the configured subscriber options. */ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 117: /** @brief Returns the configured subscriber options. */. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:118:    const ChannelSubscriberOptions &GetOptions() const { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 118: const ChannelSubscriberOptions &GetOptions() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp:126:    ChannelSubscriberOptions options_; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_subscriber.hpp to 126: ChannelSubscriberOptions options_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_factory.hpp:24: * @brief Process-wide factory for DDS publishers and subscribers. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/channel/channel_factory.hpp to 24: * @brief Process-wide factory for DDS publishers and subscribers.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:16:#include &lt;booster/robot/channel/channel_subscriber.hpp&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h to 16:#include &lt;booster/robot/channel/channel_subscriber.hpp&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:173:    void EnsureTopicSubscribersLocked(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h to 173: void EnsureTopicSubscribersLocked();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:198:    std::shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::AudioProgressTopic&gt;&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h to 198: std::shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::AudioProgressTopic&gt;&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:199:        progress_subscriber_; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h to 199: progress_subscriber_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:200:    std::shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::AudioEventTopic&gt;&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h to 200: std::shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::AudioEventTopic&gt;&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:201:        event_subscriber_; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h to 201: event_subscriber_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:202:    std::shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::AudioErrorTopic&gt;&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h to 202: std::shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::AudioErrorTopic&gt;&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:203:        error_subscriber_; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h to 203: error_subscriber_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:204:    std::shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::BluetoothEventTopic&gt;&gt; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h to 204: std::shared_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_msgs::audio::BluetoothEventTopic&gt;&gt;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h:205:        bluetooth_event_subscriber_; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/robot/audio/audio_manager.h to 205: bluetooth_event_subscriber_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/third_party/nlohmann_json/json.hpp:8671:    changed - we just simulate ungetting by modifying chars_read_total, | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/third_party/nlohmann_json/json.hpp to 8671: changed - we just simulate ungetting by modifying chars_read_total,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/third_party/nlohmann_json/json.hpp:22151:    /// @brief returns the maximum possible number of elements | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/third_party/nlohmann_json/json.hpp to 22151: /// @brief returns the maximum possible number of elements. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:16: * @file Odometry.h | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 16: * @file Odometry.h. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:23:#ifndef _FAST_DDS_GENERATED_NAV_MSGS_MSG_ODOMETRY_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 23:#ifndef _FAST_DDS_GENERATED_NAV_MSGS_MSG_ODOMETRY_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:24:#define _FAST_DDS_GENERATED_NAV_MSGS_MSG_ODOMETRY_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 24:#define _FAST_DDS_GENERATED_NAV_MSGS_MSG_ODOMETRY_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:47:    Generated Odometry is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 47: Generated Odometry is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:68:#if defined(ODOMETRY_SOURCE) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 68:#if defined(ODOMETRY_SOURCE). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:69:#define ODOMETRY_DllAPI __declspec(dllexport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 69:#define ODOMETRY_DllAPI __declspec(dllexport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:71:#define ODOMETRY_DllAPI __declspec(dllimport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 71:#define ODOMETRY_DllAPI __declspec(dllimport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:72:#endif  // ODOMETRY_SOURCE | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 72:#endif // ODOMETRY_SOURCE. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:74:#define ODOMETRY_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 74:#define ODOMETRY_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:77:#define ODOMETRY_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 77:#define ODOMETRY_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:92: * @brief This class represents the structure Odometry defined by the user in | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 92: * @brief This class represents the structure Odometry defined by the user in. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:94: * @ingroup Odometry | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 94: * @ingroup Odometry. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:96:class Odometry : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 96:class Odometry : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:100:   * @param x Reference to the object nav_msgs::msg::Odometry that will be | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 100: * @param x Reference to the object nav_msgs::msg::Odometry that will be. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:103:  eProsima_user_DllExport Odometry(const Odometry& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 103: eProsima_user_DllExport Odometry(const Odometry& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:107:   * @param x Reference to the object nav_msgs::msg::Odometry that will be | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 107: * @param x Reference to the object nav_msgs::msg::Odometry that will be. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:110:  eProsima_user_DllExport Odometry(Odometry&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 110: eProsima_user_DllExport Odometry(Odometry&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:114:   * @param x Reference to the object nav_msgs::msg::Odometry that will be | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 114: * @param x Reference to the object nav_msgs::msg::Odometry that will be. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:117:  eProsima_user_DllExport Odometry& operator=(const Odometry& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 117: eProsima_user_DllExport Odometry& operator=(const Odometry& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:121:   * @param x Reference to the object nav_msgs::msg::Odometry that will be | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 121: * @param x Reference to the object nav_msgs::msg::Odometry that will be. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:124:  eProsima_user_DllExport Odometry& operator=(Odometry&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 124: eProsima_user_DllExport Odometry& operator=(Odometry&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:128:   * @param x nav_msgs::msg::Odometry object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 128: * @param x nav_msgs::msg::Odometry object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:130:  eProsima_user_DllExport bool operator==(const Odometry& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 130: eProsima_user_DllExport bool operator==(const Odometry& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:134:   * @param x nav_msgs::msg::Odometry object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 134: * @param x nav_msgs::msg::Odometry object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:136:  eProsima_user_DllExport bool operator!=(const Odometry& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 136: eProsima_user_DllExport bool operator!=(const Odometry& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:248:  typedef Odometry type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 248: typedef Odometry type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:250:  eProsima_user_DllExport Odometry(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 250: eProsima_user_DllExport Odometry();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:252:  eProsima_user_DllExport ~Odometry() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 252: eProsima_user_DllExport ~Odometry() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h:327:#endif  // _FAST_DDS_GENERATED_NAV_MSGS_MSG_ODOMETRY_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/nav_msgs/Odometry.h to 327:#endif // _FAST_DDS_GENERATED_NAV_MSGS_MSG_ODOMETRY_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:16: * @file Odometer.h | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 16: * @file Odometer.h. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ODOMETER_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ODOMETER_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ODOMETER_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ODOMETER_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:47:    Generated Odometer is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 47: Generated Odometer is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:64:#if defined(ODOMETER_SOURCE) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 64:#if defined(ODOMETER_SOURCE). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:65:#define ODOMETER_DllAPI __declspec(dllexport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 65:#define ODOMETER_DllAPI __declspec(dllexport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:67:#define ODOMETER_DllAPI __declspec(dllimport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 67:#define ODOMETER_DllAPI __declspec(dllimport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:68:#endif  // ODOMETER_SOURCE | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 68:#endif // ODOMETER_SOURCE. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:70:#define ODOMETER_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 70:#define ODOMETER_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:73:#define ODOMETER_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 73:#define ODOMETER_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:88: * @brief This class represents the structure Odometer defined by the user in | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 88: * @brief This class represents the structure Odometer defined by the user in. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:90: * @ingroup Odometer | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 90: * @ingroup Odometer. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:92:class Odometer : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 92:class Odometer : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:96:   * @param x Reference to the object booster_interface::msg::Odometer that will | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 96: * @param x Reference to the object booster_interface::msg::Odometer that will. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:99:  eProsima_user_DllExport Odometer(const Odometer& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 99: eProsima_user_DllExport Odometer(const Odometer& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:103:   * @param x Reference to the object booster_interface::msg::Odometer that will | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 103: * @param x Reference to the object booster_interface::msg::Odometer that will. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:106:  eProsima_user_DllExport Odometer(Odometer&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 106: eProsima_user_DllExport Odometer(Odometer&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:110:   * @param x Reference to the object booster_interface::msg::Odometer that will | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 110: * @param x Reference to the object booster_interface::msg::Odometer that will. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:113:  eProsima_user_DllExport Odometer& operator=(const Odometer& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 113: eProsima_user_DllExport Odometer& operator=(const Odometer& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:117:   * @param x Reference to the object booster_interface::msg::Odometer that will | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 117: * @param x Reference to the object booster_interface::msg::Odometer that will. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:120:  eProsima_user_DllExport Odometer& operator=(Odometer&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 120: eProsima_user_DllExport Odometer& operator=(Odometer&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:124:   * @param x booster_interface::msg::Odometer object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 124: * @param x booster_interface::msg::Odometer object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:126:  eProsima_user_DllExport bool operator==(const Odometer& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 126: eProsima_user_DllExport bool operator==(const Odometer& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:130:   * @param x booster_interface::msg::Odometer object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 130: * @param x booster_interface::msg::Odometer object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:132:  eProsima_user_DllExport bool operator!=(const Odometer& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 132: eProsima_user_DllExport bool operator!=(const Odometer& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:194:  typedef Odometer type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 194: typedef Odometer type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:196:  eProsima_user_DllExport Odometer(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 196: eProsima_user_DllExport Odometer();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:198:  eProsima_user_DllExport ~Odometer() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 198: eProsima_user_DllExport ~Odometer() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h:273:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ODOMETER_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/Odometer.h to 273:#endif // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ODOMETER_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:16: * @file RobotStates.h | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 16: * @file RobotStates.h. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATES_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATES_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATES_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATES_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:45:#include "RobotStates.h" | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 45:#include "RobotStates.h". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:49:    Generated RobotStates is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 49: Generated RobotStates is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:66:#if defined(ROBOTSTATES_SOURCE) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 66:#if defined(ROBOTSTATES_SOURCE). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:67:#define ROBOTSTATES_DllAPI __declspec(dllexport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 67:#define ROBOTSTATES_DllAPI __declspec(dllexport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:69:#define ROBOTSTATES_DllAPI __declspec(dllimport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 69:#define ROBOTSTATES_DllAPI __declspec(dllimport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:70:#endif  // ROBOTSTATES_SOURCE | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 70:#endif // ROBOTSTATES_SOURCE. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:72:#define ROBOTSTATES_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 72:#define ROBOTSTATES_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:75:#define ROBOTSTATES_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 75:#define ROBOTSTATES_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:90: * @brief This class represents the structure RobotStatesMsg defined by the user | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 90: * @brief This class represents the structure RobotStatesMsg defined by the user. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:92: * @ingroup RobotStates | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 92: * @ingroup RobotStates. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:94:class RobotStatesMsg : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 94:class RobotStatesMsg : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:98:   * @param x Reference to the object booster_interface::msg::RobotStatesMsg | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 98: * @param x Reference to the object booster_interface::msg::RobotStatesMsg. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:101:  eProsima_user_DllExport RobotStatesMsg(const RobotStatesMsg& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 101: eProsima_user_DllExport RobotStatesMsg(const RobotStatesMsg& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:105:   * @param x Reference to the object booster_interface::msg::RobotStatesMsg | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 105: * @param x Reference to the object booster_interface::msg::RobotStatesMsg. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:108:  eProsima_user_DllExport RobotStatesMsg(RobotStatesMsg&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 108: eProsima_user_DllExport RobotStatesMsg(RobotStatesMsg&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:112:   * @param x Reference to the object booster_interface::msg::RobotStatesMsg | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 112: * @param x Reference to the object booster_interface::msg::RobotStatesMsg. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:115:  eProsima_user_DllExport RobotStatesMsg& operator=(const RobotStatesMsg& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 115: eProsima_user_DllExport RobotStatesMsg& operator=(const RobotStatesMsg& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:119:   * @param x Reference to the object booster_interface::msg::RobotStatesMsg | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 119: * @param x Reference to the object booster_interface::msg::RobotStatesMsg. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:122:  eProsima_user_DllExport RobotStatesMsg& operator=( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 122: eProsima_user_DllExport RobotStatesMsg& operator=(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:123:      RobotStatesMsg&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 123: RobotStatesMsg&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:127:   * @param x booster_interface::msg::RobotStatesMsg object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 127: * @param x booster_interface::msg::RobotStatesMsg object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:129:  eProsima_user_DllExport bool operator==(const RobotStatesMsg& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 129: eProsima_user_DllExport bool operator==(const RobotStatesMsg& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:133:   * @param x booster_interface::msg::RobotStatesMsg object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 133: * @param x booster_interface::msg::RobotStatesMsg object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:135:  eProsima_user_DllExport bool operator!=(const RobotStatesMsg& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 135: eProsima_user_DllExport bool operator!=(const RobotStatesMsg& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:206:  typedef RobotStatesMsg type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 206: typedef RobotStatesMsg type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:208:  eProsima_user_DllExport RobotStatesMsg(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 208: eProsima_user_DllExport RobotStatesMsg();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:210:  eProsima_user_DllExport ~RobotStatesMsg() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 210: eProsima_user_DllExport ~RobotStatesMsg() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h:285:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATES_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStates.h to 285:#endif // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATES_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:16: * @file FallDownState.h | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 16: * @file FallDownState.h. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_FALLDOWNSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_FALLDOWNSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_FALLDOWNSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_FALLDOWNSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:47:    Generated FallDownState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 47: Generated FallDownState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:64:#if defined(FALLDOWNSTATE_SOURCE) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 64:#if defined(FALLDOWNSTATE_SOURCE). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:65:#define FALLDOWNSTATE_DllAPI __declspec(dllexport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 65:#define FALLDOWNSTATE_DllAPI __declspec(dllexport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:67:#define FALLDOWNSTATE_DllAPI __declspec(dllimport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 67:#define FALLDOWNSTATE_DllAPI __declspec(dllimport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:68:#endif  // FALLDOWNSTATE_SOURCE | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 68:#endif // FALLDOWNSTATE_SOURCE. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:70:#define FALLDOWNSTATE_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 70:#define FALLDOWNSTATE_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:73:#define FALLDOWNSTATE_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 73:#define FALLDOWNSTATE_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:88: * @brief This class represents the enumeration FallDownStateType defined by the | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 88: * @brief This class represents the enumeration FallDownStateType defined by the. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:90: * @ingroup FallDownState | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 90: * @ingroup FallDownState. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:92:enum FallDownStateType : uint32_t { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 92:enum FallDownStateType : uint32_t {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:100: * @brief This class represents the structure FallDownState defined by the user | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 100: * @brief This class represents the structure FallDownState defined by the user. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:102: * @ingroup FallDownState | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 102: * @ingroup FallDownState. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:104:class FallDownState : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 104:class FallDownState : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:108:   * @param x Reference to the object booster_interface::msg::FallDownState that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 108: * @param x Reference to the object booster_interface::msg::FallDownState that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:111:  eProsima_user_DllExport FallDownState(const FallDownState& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 111: eProsima_user_DllExport FallDownState(const FallDownState& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:115:   * @param x Reference to the object booster_interface::msg::FallDownState that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 115: * @param x Reference to the object booster_interface::msg::FallDownState that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:118:  eProsima_user_DllExport FallDownState(FallDownState&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 118: eProsima_user_DllExport FallDownState(FallDownState&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:122:   * @param x Reference to the object booster_interface::msg::FallDownState that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 122: * @param x Reference to the object booster_interface::msg::FallDownState that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:125:  eProsima_user_DllExport FallDownState& operator=(const FallDownState& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 125: eProsima_user_DllExport FallDownState& operator=(const FallDownState& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:129:   * @param x Reference to the object booster_interface::msg::FallDownState that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 129: * @param x Reference to the object booster_interface::msg::FallDownState that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:132:  eProsima_user_DllExport FallDownState& operator=(FallDownState&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 132: eProsima_user_DllExport FallDownState& operator=(FallDownState&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:136:   * @param x booster_interface::msg::FallDownState object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 136: * @param x booster_interface::msg::FallDownState object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:138:  eProsima_user_DllExport bool operator==(const FallDownState& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 138: eProsima_user_DllExport bool operator==(const FallDownState& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:142:   * @param x booster_interface::msg::FallDownState object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 142: * @param x booster_interface::msg::FallDownState object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:144:  eProsima_user_DllExport bool operator!=(const FallDownState& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 144: eProsima_user_DllExport bool operator!=(const FallDownState& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:151:      booster_interface::msg::FallDownStateType _fall_down_state); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 151: booster_interface::msg::FallDownStateType _fall_down_state);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:157:  eProsima_user_DllExport booster_interface::msg::FallDownStateType | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 157: eProsima_user_DllExport booster_interface::msg::FallDownStateType. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:164:  eProsima_user_DllExport booster_interface::msg::FallDownStateType& | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 164: eProsima_user_DllExport booster_interface::msg::FallDownStateType&. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:187:  booster_interface::msg::FallDownStateType m_fall_down_state{ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 187: booster_interface::msg::FallDownStateType m_fall_down_state{. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:192:  typedef FallDownState type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 192: typedef FallDownState type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:194:  eProsima_user_DllExport FallDownState(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 194: eProsima_user_DllExport FallDownState();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:196:  eProsima_user_DllExport ~FallDownState() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 196: eProsima_user_DllExport ~FallDownState() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h:271:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_FALLDOWNSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/FallDownState.h to 271:#endif // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_FALLDOWNSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:16: * @file ImuInfo.h | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 16: * @file ImuInfo.h. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUINFO_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUINFO_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUINFO_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUINFO_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:47:    Generated ImuInfo is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 47: Generated ImuInfo is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:64:#if defined(IMUINFO_SOURCE) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 64:#if defined(IMUINFO_SOURCE). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:65:#define IMUINFO_DllAPI __declspec(dllexport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 65:#define IMUINFO_DllAPI __declspec(dllexport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:67:#define IMUINFO_DllAPI __declspec(dllimport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 67:#define IMUINFO_DllAPI __declspec(dllimport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:68:#endif  // IMUINFO_SOURCE | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 68:#endif // IMUINFO_SOURCE. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:70:#define IMUINFO_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 70:#define IMUINFO_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:73:#define IMUINFO_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 73:#define IMUINFO_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:88: * @brief This class represents the enumeration ImuModel defined by the user in | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 88: * @brief This class represents the enumeration ImuModel defined by the user in. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:90: * @ingroup ImuInfo | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 90: * @ingroup ImuInfo. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:92:enum ImuModel : uint32_t { IMU_MODEL_UNKNOWN, IMU_MODEL_HI13R4N }; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 92:enum ImuModel : uint32_t { IMU_MODEL_UNKNOWN, IMU_MODEL_HI13R4N };. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:95: * @brief This class represents the structure ImuInfo defined by the user in the | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 95: * @brief This class represents the structure ImuInfo defined by the user in the. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:97: * @ingroup ImuInfo | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 97: * @ingroup ImuInfo. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:99:class ImuInfo : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 99:class ImuInfo : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:103:   * @param x Reference to the object booster_interface::msg::ImuInfo that will | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 103: * @param x Reference to the object booster_interface::msg::ImuInfo that will. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:106:  eProsima_user_DllExport ImuInfo(const ImuInfo& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 106: eProsima_user_DllExport ImuInfo(const ImuInfo& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:110:   * @param x Reference to the object booster_interface::msg::ImuInfo that will | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 110: * @param x Reference to the object booster_interface::msg::ImuInfo that will. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:113:  eProsima_user_DllExport ImuInfo(ImuInfo&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 113: eProsima_user_DllExport ImuInfo(ImuInfo&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:117:   * @param x Reference to the object booster_interface::msg::ImuInfo that will | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 117: * @param x Reference to the object booster_interface::msg::ImuInfo that will. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 274 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:120:  eProsima_user_DllExport ImuInfo& operator=(const ImuInfo& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 120: eProsima_user_DllExport ImuInfo& operator=(const ImuInfo& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 275 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:124:   * @param x Reference to the object booster_interface::msg::ImuInfo that will | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 124: * @param x Reference to the object booster_interface::msg::ImuInfo that will. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:127:  eProsima_user_DllExport ImuInfo& operator=(ImuInfo&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 127: eProsima_user_DllExport ImuInfo& operator=(ImuInfo&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:131:   * @param x booster_interface::msg::ImuInfo object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 131: * @param x booster_interface::msg::ImuInfo object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:133:  eProsima_user_DllExport bool operator==(const ImuInfo& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 133: eProsima_user_DllExport bool operator==(const ImuInfo& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:137:   * @param x booster_interface::msg::ImuInfo object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 137: * @param x booster_interface::msg::ImuInfo object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:139:  eProsima_user_DllExport bool operator!=(const ImuInfo& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 139: eProsima_user_DllExport bool operator!=(const ImuInfo& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:212:  eProsima_user_DllExport void model(booster_interface::msg::ImuModel _model); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 212: eProsima_user_DllExport void model(booster_interface::msg::ImuModel _model);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:218:  eProsima_user_DllExport booster_interface::msg::ImuModel model() const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 218: eProsima_user_DllExport booster_interface::msg::ImuModel model() const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:224:  eProsima_user_DllExport booster_interface::msg::ImuModel& model(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 224: eProsima_user_DllExport booster_interface::msg::ImuModel& model();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:230:  booster_interface::msg::ImuModel m_model{ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 230: booster_interface::msg::ImuModel m_model{. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:231:      booster_interface::msg::IMU_MODEL_UNKNOWN}; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 231: booster_interface::msg::IMU_MODEL_UNKNOWN};. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:235:  typedef ImuInfo type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 235: typedef ImuInfo type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:237:  eProsima_user_DllExport ImuInfo(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 237: eProsima_user_DllExport ImuInfo();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:239:  eProsima_user_DllExport ~ImuInfo() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 239: eProsima_user_DllExport ~ImuInfo() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:309:class ImuInfoList : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 309:class ImuInfoList : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:313:   * @param x Reference to the object booster_interface::msg::ImuInfoList that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 313: * @param x Reference to the object booster_interface::msg::ImuInfoList that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:316:  eProsima_user_DllExport ImuInfoList(const ImuInfoList& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 316: eProsima_user_DllExport ImuInfoList(const ImuInfoList& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:320:   * @param x Reference to the object booster_interface::msg::ImuInfoList that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 320: * @param x Reference to the object booster_interface::msg::ImuInfoList that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:323:  eProsima_user_DllExport ImuInfoList(ImuInfoList&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 323: eProsima_user_DllExport ImuInfoList(ImuInfoList&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:327:   * @param x Reference to the object booster_interface::msg::ImuInfoList that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 327: * @param x Reference to the object booster_interface::msg::ImuInfoList that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:330:  eProsima_user_DllExport ImuInfoList& operator=(const ImuInfoList& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 330: eProsima_user_DllExport ImuInfoList& operator=(const ImuInfoList& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:334:   * @param x Reference to the object booster_interface::msg::ImuInfoList that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 334: * @param x Reference to the object booster_interface::msg::ImuInfoList that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:337:  eProsima_user_DllExport ImuInfoList& operator=(ImuInfoList&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 337: eProsima_user_DllExport ImuInfoList& operator=(ImuInfoList&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:341:   * @param x booster_interface::msg::ImuInfoList object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 341: * @param x booster_interface::msg::ImuInfoList object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:343:  eProsima_user_DllExport bool operator==(const ImuInfoList& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 343: eProsima_user_DllExport bool operator==(const ImuInfoList& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:347:   * @param x booster_interface::msg::ImuInfoList object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 347: * @param x booster_interface::msg::ImuInfoList object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:349:  eProsima_user_DllExport bool operator!=(const ImuInfoList& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 349: eProsima_user_DllExport bool operator!=(const ImuInfoList& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:352:   * @brief This function copies the value in member imus | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 352: * @brief This function copies the value in member imus. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:353:   * @param _imus New value to be copied in member imus | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 353: * @param _imus New value to be copied in member imus. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:355:  eProsima_user_DllExport void imus( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 355: eProsima_user_DllExport void imus(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:356:      const std::vector&lt;booster_interface::msg::ImuInfo&gt;& _imus); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 356: const std::vector&lt;booster_interface::msg::ImuInfo&gt;& _imus);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:359:   * @brief This function moves the value in member imus | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 359: * @brief This function moves the value in member imus. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:360:   * @param _imus New value to be moved in member imus | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 360: * @param _imus New value to be moved in member imus. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 308 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:362:  eProsima_user_DllExport void imus( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 362: eProsima_user_DllExport void imus(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:363:      std::vector&lt;booster_interface::msg::ImuInfo&gt;&& _imus); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 363: std::vector&lt;booster_interface::msg::ImuInfo&gt;&& _imus);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:366:   * @brief This function returns a constant reference to member imus | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 366: * @brief This function returns a constant reference to member imus. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:367:   * @return Constant reference to member imus | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 367: * @return Constant reference to member imus. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:369:  eProsima_user_DllExport const std::vector&lt;booster_interface::msg::ImuInfo&gt;& | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 369: eProsima_user_DllExport const std::vector&lt;booster_interface::msg::ImuInfo&gt;&. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:370:  imus() const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 370: imus() const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 314 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:373:   * @brief This function returns a reference to member imus | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 373: * @brief This function returns a reference to member imus. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 315 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:374:   * @return Reference to member imus | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 374: * @return Reference to member imus. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:376:  eProsima_user_DllExport std::vector&lt;booster_interface::msg::ImuInfo&gt;& imus(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 376: eProsima_user_DllExport std::vector&lt;booster_interface::msg::ImuInfo&gt;& imus();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:379:  std::vector&lt;booster_interface::msg::ImuInfo&gt; m_imus; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 379: std::vector&lt;booster_interface::msg::ImuInfo&gt; m_imus;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:383:  typedef ImuInfoList type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 383: typedef ImuInfoList type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:385:  eProsima_user_DllExport ImuInfoList(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 385: eProsima_user_DllExport ImuInfoList();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:387:  eProsima_user_DllExport ~ImuInfoList() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 387: eProsima_user_DllExport ~ImuInfoList() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h:461:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUINFO_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuInfo.h to 461:#endif // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUINFO_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:16: * @file RemoteControllerState.h | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 16: * @file RemoteControllerState.h. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_REMOTECONTROLLERSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_REMOTECONTROLLERSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_REMOTECONTROLLERSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_REMOTECONTROLLERSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:47:    Generated RemoteControllerState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 47: Generated RemoteControllerState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:64:#if defined(REMOTECONTROLLERSTATE_SOURCE) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 64:#if defined(REMOTECONTROLLERSTATE_SOURCE). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:65:#define REMOTECONTROLLERSTATE_DllAPI __declspec(dllexport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 65:#define REMOTECONTROLLERSTATE_DllAPI __declspec(dllexport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:67:#define REMOTECONTROLLERSTATE_DllAPI __declspec(dllimport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 67:#define REMOTECONTROLLERSTATE_DllAPI __declspec(dllimport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:68:#endif  // REMOTECONTROLLERSTATE_SOURCE | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 68:#endif // REMOTECONTROLLERSTATE_SOURCE. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 330 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:70:#define REMOTECONTROLLERSTATE_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 70:#define REMOTECONTROLLERSTATE_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:73:#define REMOTECONTROLLERSTATE_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 73:#define REMOTECONTROLLERSTATE_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:88: * @brief This class represents the structure RemoteControllerState defined by | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 88: * @brief This class represents the structure RemoteControllerState defined by. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:90: * @ingroup RemoteControllerState | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 90: * @ingroup RemoteControllerState. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:92:class RemoteControllerState : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 92:class RemoteControllerState : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:97:   * booster_interface::msg::RemoteControllerState that will be copied. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 97: * booster_interface::msg::RemoteControllerState that will be copied.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 336 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:99:  eProsima_user_DllExport RemoteControllerState(const RemoteControllerState& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 99: eProsima_user_DllExport RemoteControllerState(const RemoteControllerState& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 337 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:104:   * booster_interface::msg::RemoteControllerState that will be copied. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 104: * booster_interface::msg::RemoteControllerState that will be copied.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:106:  eProsima_user_DllExport RemoteControllerState( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 106: eProsima_user_DllExport RemoteControllerState(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:107:      RemoteControllerState&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 107: RemoteControllerState&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:112:   * booster_interface::msg::RemoteControllerState that will be copied. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 112: * booster_interface::msg::RemoteControllerState that will be copied.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:114:  eProsima_user_DllExport RemoteControllerState& operator=( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 114: eProsima_user_DllExport RemoteControllerState& operator=(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:115:      const RemoteControllerState& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 115: const RemoteControllerState& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:120:   * booster_interface::msg::RemoteControllerState that will be copied. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 120: * booster_interface::msg::RemoteControllerState that will be copied.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:122:  eProsima_user_DllExport RemoteControllerState& operator=( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 122: eProsima_user_DllExport RemoteControllerState& operator=(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:123:      RemoteControllerState&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 123: RemoteControllerState&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:127:   * @param x booster_interface::msg::RemoteControllerState object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 127: * @param x booster_interface::msg::RemoteControllerState object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:129:  eProsima_user_DllExport bool operator==(const RemoteControllerState& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 129: eProsima_user_DllExport bool operator==(const RemoteControllerState& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 348 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:133:   * @param x booster_interface::msg::RemoteControllerState object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 133: * @param x booster_interface::msg::RemoteControllerState object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:135:  eProsima_user_DllExport bool operator!=(const RemoteControllerState& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 135: eProsima_user_DllExport bool operator!=(const RemoteControllerState& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 350 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:653:  typedef RemoteControllerState type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 653: typedef RemoteControllerState type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:655:  eProsima_user_DllExport RemoteControllerState(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 655: eProsima_user_DllExport RemoteControllerState();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 352 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:657:  eProsima_user_DllExport ~RemoteControllerState() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 657: eProsima_user_DllExport ~RemoteControllerState() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h:732:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_REMOTECONTROLLERSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RemoteControllerState.h to 732:#endif // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_REMOTECONTROLLERSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 354 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:16: * @file RobotStatusDdsMsg.h | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 16: * @file RobotStatusDdsMsg.h. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATUSDDSMSG_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATUSDDSMSG_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATUSDDSMSG_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATUSDDSMSG_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:47:    Generated RobotStatusDdsMsg is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 47: Generated RobotStatusDdsMsg is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:52:#include "RobotDdsBatteryStatus.h" | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 52:#include "RobotDdsBatteryStatus.h". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:53:#include "RobotDdsImuStatus.h" | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 53:#include "RobotDdsImuStatus.h". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:68:#if defined(ROBOTSTATUSDDSMSG_SOURCE) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 68:#if defined(ROBOTSTATUSDDSMSG_SOURCE). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:69:#define ROBOTSTATUSDDSMSG_DllAPI __declspec(dllexport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 69:#define ROBOTSTATUSDDSMSG_DllAPI __declspec(dllexport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:71:#define ROBOTSTATUSDDSMSG_DllAPI __declspec(dllimport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 71:#define ROBOTSTATUSDDSMSG_DllAPI __declspec(dllimport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:72:#endif  // ROBOTSTATUSDDSMSG_SOURCE | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 72:#endif // ROBOTSTATUSDDSMSG_SOURCE. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:74:#define ROBOTSTATUSDDSMSG_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 74:#define ROBOTSTATUSDDSMSG_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 365 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:77:#define ROBOTSTATUSDDSMSG_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 77:#define ROBOTSTATUSDDSMSG_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 366 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:92: * @brief This class represents the structure RobotStatusDdsMsg defined by the | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 92: * @brief This class represents the structure RobotStatusDdsMsg defined by the. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:94: * @ingroup RobotStatusDdsMsg | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 94: * @ingroup RobotStatusDdsMsg. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:96:class RobotStatusDdsMsg : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 96:class RobotStatusDdsMsg : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:100:   * @param x Reference to the object booster_interface::msg::RobotStatusDdsMsg | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 100: * @param x Reference to the object booster_interface::msg::RobotStatusDdsMsg. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:103:  eProsima_user_DllExport RobotStatusDdsMsg(const RobotStatusDdsMsg& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 103: eProsima_user_DllExport RobotStatusDdsMsg(const RobotStatusDdsMsg& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 371 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:107:   * @param x Reference to the object booster_interface::msg::RobotStatusDdsMsg | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 107: * @param x Reference to the object booster_interface::msg::RobotStatusDdsMsg. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:110:  eProsima_user_DllExport RobotStatusDdsMsg(RobotStatusDdsMsg&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 110: eProsima_user_DllExport RobotStatusDdsMsg(RobotStatusDdsMsg&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 373 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:114:   * @param x Reference to the object booster_interface::msg::RobotStatusDdsMsg | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 114: * @param x Reference to the object booster_interface::msg::RobotStatusDdsMsg. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:117:  eProsima_user_DllExport RobotStatusDdsMsg& operator=( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 117: eProsima_user_DllExport RobotStatusDdsMsg& operator=(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:118:      const RobotStatusDdsMsg& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 118: const RobotStatusDdsMsg& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:122:   * @param x Reference to the object booster_interface::msg::RobotStatusDdsMsg | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 122: * @param x Reference to the object booster_interface::msg::RobotStatusDdsMsg. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:125:  eProsima_user_DllExport RobotStatusDdsMsg& operator=( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 125: eProsima_user_DllExport RobotStatusDdsMsg& operator=(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:126:      RobotStatusDdsMsg&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 126: RobotStatusDdsMsg&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:130:   * @param x booster_interface::msg::RobotStatusDdsMsg object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 130: * @param x booster_interface::msg::RobotStatusDdsMsg object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:132:  eProsima_user_DllExport bool operator==(const RobotStatusDdsMsg& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 132: eProsima_user_DllExport bool operator==(const RobotStatusDdsMsg& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:136:   * @param x booster_interface::msg::RobotStatusDdsMsg object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 136: * @param x booster_interface::msg::RobotStatusDdsMsg object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:138:  eProsima_user_DllExport bool operator!=(const RobotStatusDdsMsg& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 138: eProsima_user_DllExport bool operator!=(const RobotStatusDdsMsg& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:172:   * @brief This function copies the value in member imu_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 172: * @brief This function copies the value in member imu_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:173:   * @param _imu_vec New value to be copied in member imu_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 173: * @param _imu_vec New value to be copied in member imu_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 385 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:175:  eProsima_user_DllExport void imu_vec( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 175: eProsima_user_DllExport void imu_vec(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 386 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:176:      const std::vector&lt;booster_interface::msg::RobotDdsImuStatus&gt;& _imu_vec); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 176: const std::vector&lt;booster_interface::msg::RobotDdsImuStatus&gt;& _imu_vec);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 387 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:179:   * @brief This function moves the value in member imu_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 179: * @brief This function moves the value in member imu_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:180:   * @param _imu_vec New value to be moved in member imu_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 180: * @param _imu_vec New value to be moved in member imu_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:182:  eProsima_user_DllExport void imu_vec( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 182: eProsima_user_DllExport void imu_vec(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 390 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:183:      std::vector&lt;booster_interface::msg::RobotDdsImuStatus&gt;&& _imu_vec); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 183: std::vector&lt;booster_interface::msg::RobotDdsImuStatus&gt;&& _imu_vec);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 391 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:186:   * @brief This function returns a constant reference to member imu_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 186: * @brief This function returns a constant reference to member imu_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 392 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:187:   * @return Constant reference to member imu_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 187: * @return Constant reference to member imu_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:190:      std::vector&lt;booster_interface::msg::RobotDdsImuStatus&gt;& | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 190: std::vector&lt;booster_interface::msg::RobotDdsImuStatus&gt;&. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:191:      imu_vec() const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 191: imu_vec() const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 395 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:194:   * @brief This function returns a reference to member imu_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 194: * @brief This function returns a reference to member imu_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 396 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:195:   * @return Reference to member imu_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 195: * @return Reference to member imu_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 397 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:198:      std::vector&lt;booster_interface::msg::RobotDdsImuStatus&gt;& | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 198: std::vector&lt;booster_interface::msg::RobotDdsImuStatus&gt;&. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 398 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:199:      imu_vec(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 199: imu_vec();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:202:   * @brief This function copies the value in member battery_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 202: * @brief This function copies the value in member battery_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 400 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:203:   * @param _battery_vec New value to be copied in member battery_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 203: * @param _battery_vec New value to be copied in member battery_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:205:  eProsima_user_DllExport void battery_vec( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 205: eProsima_user_DllExport void battery_vec(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 402 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:206:      const std::vector&lt;booster_interface::msg::RobotDdsBatteryStatus&gt;& | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 206: const std::vector&lt;booster_interface::msg::RobotDdsBatteryStatus&gt;&. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 403 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:207:          _battery_vec); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 207: _battery_vec);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 404 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:210:   * @brief This function moves the value in member battery_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 210: * @brief This function moves the value in member battery_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 405 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:211:   * @param _battery_vec New value to be moved in member battery_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 211: * @param _battery_vec New value to be moved in member battery_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 406 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:213:  eProsima_user_DllExport void battery_vec( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 213: eProsima_user_DllExport void battery_vec(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 407 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:214:      std::vector&lt;booster_interface::msg::RobotDdsBatteryStatus&gt;&& | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 214: std::vector&lt;booster_interface::msg::RobotDdsBatteryStatus&gt;&&. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:215:          _battery_vec); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 215: _battery_vec);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 409 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:218:   * @brief This function returns a constant reference to member battery_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 218: * @brief This function returns a constant reference to member battery_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:219:   * @return Constant reference to member battery_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 219: * @return Constant reference to member battery_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:222:      std::vector&lt;booster_interface::msg::RobotDdsBatteryStatus&gt;& | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 222: std::vector&lt;booster_interface::msg::RobotDdsBatteryStatus&gt;&. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 412 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:223:      battery_vec() const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 223: battery_vec() const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 413 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:226:   * @brief This function returns a reference to member battery_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 226: * @brief This function returns a reference to member battery_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 414 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:227:   * @return Reference to member battery_vec | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 227: * @return Reference to member battery_vec. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:230:      std::vector&lt;booster_interface::msg::RobotDdsBatteryStatus&gt;& | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 230: std::vector&lt;booster_interface::msg::RobotDdsBatteryStatus&gt;&. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:231:      battery_vec(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 231: battery_vec();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:235:  std::vector&lt;booster_interface::msg::RobotDdsImuStatus&gt; m_imu_vec; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 235: std::vector&lt;booster_interface::msg::RobotDdsImuStatus&gt; m_imu_vec;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 418 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:236:  std::vector&lt;booster_interface::msg::RobotDdsBatteryStatus&gt; m_battery_vec; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 236: std::vector&lt;booster_interface::msg::RobotDdsBatteryStatus&gt; m_battery_vec;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 419 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:239:  typedef RobotStatusDdsMsg type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 239: typedef RobotStatusDdsMsg type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 420 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:241:  eProsima_user_DllExport RobotStatusDdsMsg(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 241: eProsima_user_DllExport RobotStatusDdsMsg();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 421 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:243:  eProsima_user_DllExport ~RobotStatusDdsMsg() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 243: eProsima_user_DllExport ~RobotStatusDdsMsg() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 422 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h:318:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATUSDDSMSG_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotStatusDdsMsg.h to 318:#endif // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTSTATUSDDSMSG_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 423 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:16: * @file BatteryState.h | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 16: * @file BatteryState.h. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 424 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_BATTERYSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_BATTERYSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_BATTERYSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_BATTERYSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 426 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:47:    Generated BatteryState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 47: Generated BatteryState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 427 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:64:#if defined(BATTERYSTATE_SOURCE) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 64:#if defined(BATTERYSTATE_SOURCE). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 428 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:65:#define BATTERYSTATE_DllAPI __declspec(dllexport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 65:#define BATTERYSTATE_DllAPI __declspec(dllexport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 429 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:67:#define BATTERYSTATE_DllAPI __declspec(dllimport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 67:#define BATTERYSTATE_DllAPI __declspec(dllimport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 430 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:68:#endif  // BATTERYSTATE_SOURCE | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 68:#endif // BATTERYSTATE_SOURCE. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 431 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:70:#define BATTERYSTATE_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 70:#define BATTERYSTATE_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 432 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:73:#define BATTERYSTATE_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 73:#define BATTERYSTATE_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:88: * @brief This class represents the structure BatteryState defined by the user | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 88: * @brief This class represents the structure BatteryState defined by the user. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 434 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:90: * @ingroup BatteryState | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 90: * @ingroup BatteryState. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 435 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:92:class BatteryState : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 92:class BatteryState : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 436 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:96:   * @param x Reference to the object booster_interface::msg::BatteryState that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 96: * @param x Reference to the object booster_interface::msg::BatteryState that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 437 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:99:  eProsima_user_DllExport BatteryState(const BatteryState& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 99: eProsima_user_DllExport BatteryState(const BatteryState& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 438 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:103:   * @param x Reference to the object booster_interface::msg::BatteryState that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 103: * @param x Reference to the object booster_interface::msg::BatteryState that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 439 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:106:  eProsima_user_DllExport BatteryState(BatteryState&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 106: eProsima_user_DllExport BatteryState(BatteryState&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 440 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:110:   * @param x Reference to the object booster_interface::msg::BatteryState that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 110: * @param x Reference to the object booster_interface::msg::BatteryState that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 441 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:113:  eProsima_user_DllExport BatteryState& operator=(const BatteryState& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 113: eProsima_user_DllExport BatteryState& operator=(const BatteryState& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 442 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:117:   * @param x Reference to the object booster_interface::msg::BatteryState that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 117: * @param x Reference to the object booster_interface::msg::BatteryState that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 443 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:120:  eProsima_user_DllExport BatteryState& operator=(BatteryState&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 120: eProsima_user_DllExport BatteryState& operator=(BatteryState&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 444 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:124:   * @param x booster_interface::msg::BatteryState object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 124: * @param x booster_interface::msg::BatteryState object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 445 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:126:  eProsima_user_DllExport bool operator==(const BatteryState& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 126: eProsima_user_DllExport bool operator==(const BatteryState& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 446 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:130:   * @param x booster_interface::msg::BatteryState object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 130: * @param x booster_interface::msg::BatteryState object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 447 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:132:  eProsima_user_DllExport bool operator!=(const BatteryState& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 132: eProsima_user_DllExport bool operator!=(const BatteryState& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 448 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:213:  typedef BatteryState type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 213: typedef BatteryState type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 449 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:215:  eProsima_user_DllExport BatteryState(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 215: eProsima_user_DllExport BatteryState();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 450 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:217:  eProsima_user_DllExport ~BatteryState() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 217: eProsima_user_DllExport ~BatteryState() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 451 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h:292:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_BATTERYSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/BatteryState.h to 292:#endif // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_BATTERYSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 452 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:16: * @file RobotDdsImuStatus.h | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 16: * @file RobotDdsImuStatus.h. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 453 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSIMUSTATUS_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSIMUSTATUS_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 454 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSIMUSTATUS_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSIMUSTATUS_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 455 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:47:    Generated RobotDdsImuStatus is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 47: Generated RobotDdsImuStatus is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 456 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:64:#if defined(ROBOTDDSIMUSTATUS_SOURCE) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 64:#if defined(ROBOTDDSIMUSTATUS_SOURCE). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 457 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:65:#define ROBOTDDSIMUSTATUS_DllAPI __declspec(dllexport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 65:#define ROBOTDDSIMUSTATUS_DllAPI __declspec(dllexport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 458 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:67:#define ROBOTDDSIMUSTATUS_DllAPI __declspec(dllimport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 67:#define ROBOTDDSIMUSTATUS_DllAPI __declspec(dllimport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 459 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:68:#endif  // ROBOTDDSIMUSTATUS_SOURCE | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 68:#endif // ROBOTDDSIMUSTATUS_SOURCE. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 460 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:70:#define ROBOTDDSIMUSTATUS_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 70:#define ROBOTDDSIMUSTATUS_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 461 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:73:#define ROBOTDDSIMUSTATUS_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 73:#define ROBOTDDSIMUSTATUS_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 462 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:88: * @brief This class represents the structure RobotDdsImuStatus defined by the | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 88: * @brief This class represents the structure RobotDdsImuStatus defined by the. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 463 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:90: * @ingroup RobotDdsImuStatus | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 90: * @ingroup RobotDdsImuStatus. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 464 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:92:class RobotDdsImuStatus : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 92:class RobotDdsImuStatus : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 465 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:96:   * @param x Reference to the object booster_interface::msg::RobotDdsImuStatus | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 96: * @param x Reference to the object booster_interface::msg::RobotDdsImuStatus. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 466 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:99:  eProsima_user_DllExport RobotDdsImuStatus(const RobotDdsImuStatus& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 99: eProsima_user_DllExport RobotDdsImuStatus(const RobotDdsImuStatus& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 467 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:103:   * @param x Reference to the object booster_interface::msg::RobotDdsImuStatus | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 103: * @param x Reference to the object booster_interface::msg::RobotDdsImuStatus. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 468 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:106:  eProsima_user_DllExport RobotDdsImuStatus(RobotDdsImuStatus&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 106: eProsima_user_DllExport RobotDdsImuStatus(RobotDdsImuStatus&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 469 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:110:   * @param x Reference to the object booster_interface::msg::RobotDdsImuStatus | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 110: * @param x Reference to the object booster_interface::msg::RobotDdsImuStatus. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 470 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:113:  eProsima_user_DllExport RobotDdsImuStatus& operator=( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 113: eProsima_user_DllExport RobotDdsImuStatus& operator=(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 471 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:114:      const RobotDdsImuStatus& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 114: const RobotDdsImuStatus& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 472 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:118:   * @param x Reference to the object booster_interface::msg::RobotDdsImuStatus | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 118: * @param x Reference to the object booster_interface::msg::RobotDdsImuStatus. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 473 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:121:  eProsima_user_DllExport RobotDdsImuStatus& operator=( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 121: eProsima_user_DllExport RobotDdsImuStatus& operator=(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 474 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:122:      RobotDdsImuStatus&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 122: RobotDdsImuStatus&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 475 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:126:   * @param x booster_interface::msg::RobotDdsImuStatus object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 126: * @param x booster_interface::msg::RobotDdsImuStatus object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 476 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:128:  eProsima_user_DllExport bool operator==(const RobotDdsImuStatus& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 128: eProsima_user_DllExport bool operator==(const RobotDdsImuStatus& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 477 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:132:   * @param x booster_interface::msg::RobotDdsImuStatus object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 132: * @param x booster_interface::msg::RobotDdsImuStatus object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 478 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:134:  eProsima_user_DllExport bool operator!=(const RobotDdsImuStatus& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 134: eProsima_user_DllExport bool operator!=(const RobotDdsImuStatus& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 479 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:221:  typedef RobotDdsImuStatus type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 221: typedef RobotDdsImuStatus type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 480 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:223:  eProsima_user_DllExport RobotDdsImuStatus(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 223: eProsima_user_DllExport RobotDdsImuStatus();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 481 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:225:  eProsima_user_DllExport ~RobotDdsImuStatus() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 225: eProsima_user_DllExport ~RobotDdsImuStatus() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 482 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h:300:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSIMUSTATUS_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsImuStatus.h to 300:#endif // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSIMUSTATUS_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 483 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:16: * @file RobotDdsBatteryStatus.h | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 16: * @file RobotDdsBatteryStatus.h. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 484 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSBATTERYSTATUS_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSBATTERYSTATUS_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 485 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSBATTERYSTATUS_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSBATTERYSTATUS_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 486 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:47:    Generated RobotDdsBatteryStatus is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 47: Generated RobotDdsBatteryStatus is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 487 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:64:#if defined(ROBOTDDSBATTERYSTATUS_SOURCE) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 64:#if defined(ROBOTDDSBATTERYSTATUS_SOURCE). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 488 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:65:#define ROBOTDDSBATTERYSTATUS_DllAPI __declspec(dllexport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 65:#define ROBOTDDSBATTERYSTATUS_DllAPI __declspec(dllexport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 489 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:67:#define ROBOTDDSBATTERYSTATUS_DllAPI __declspec(dllimport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 67:#define ROBOTDDSBATTERYSTATUS_DllAPI __declspec(dllimport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 490 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:68:#endif  // ROBOTDDSBATTERYSTATUS_SOURCE | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 68:#endif // ROBOTDDSBATTERYSTATUS_SOURCE. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 491 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:70:#define ROBOTDDSBATTERYSTATUS_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 70:#define ROBOTDDSBATTERYSTATUS_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 492 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:73:#define ROBOTDDSBATTERYSTATUS_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 73:#define ROBOTDDSBATTERYSTATUS_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 493 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:88: * @brief This class represents the structure RobotDdsBatteryStatus defined by | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 88: * @brief This class represents the structure RobotDdsBatteryStatus defined by. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 494 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:90: * @ingroup RobotDdsBatteryStatus | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 90: * @ingroup RobotDdsBatteryStatus. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 495 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:92:class RobotDdsBatteryStatus : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 92:class RobotDdsBatteryStatus : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 496 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:97:   * booster_interface::msg::RobotDdsBatteryStatus that will be copied. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 97: * booster_interface::msg::RobotDdsBatteryStatus that will be copied.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 497 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:99:  eProsima_user_DllExport RobotDdsBatteryStatus(const RobotDdsBatteryStatus& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 99: eProsima_user_DllExport RobotDdsBatteryStatus(const RobotDdsBatteryStatus& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 498 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:104:   * booster_interface::msg::RobotDdsBatteryStatus that will be copied. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 104: * booster_interface::msg::RobotDdsBatteryStatus that will be copied.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 499 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:106:  eProsima_user_DllExport RobotDdsBatteryStatus( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 106: eProsima_user_DllExport RobotDdsBatteryStatus(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 500 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:107:      RobotDdsBatteryStatus&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 107: RobotDdsBatteryStatus&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 501 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:112:   * booster_interface::msg::RobotDdsBatteryStatus that will be copied. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 112: * booster_interface::msg::RobotDdsBatteryStatus that will be copied.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 502 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:114:  eProsima_user_DllExport RobotDdsBatteryStatus& operator=( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 114: eProsima_user_DllExport RobotDdsBatteryStatus& operator=(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 503 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:115:      const RobotDdsBatteryStatus& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 115: const RobotDdsBatteryStatus& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 504 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:120:   * booster_interface::msg::RobotDdsBatteryStatus that will be copied. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 120: * booster_interface::msg::RobotDdsBatteryStatus that will be copied.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 505 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:122:  eProsima_user_DllExport RobotDdsBatteryStatus& operator=( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 122: eProsima_user_DllExport RobotDdsBatteryStatus& operator=(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 506 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:123:      RobotDdsBatteryStatus&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 123: RobotDdsBatteryStatus&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 507 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:127:   * @param x booster_interface::msg::RobotDdsBatteryStatus object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 127: * @param x booster_interface::msg::RobotDdsBatteryStatus object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 508 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:129:  eProsima_user_DllExport bool operator==(const RobotDdsBatteryStatus& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 129: eProsima_user_DllExport bool operator==(const RobotDdsBatteryStatus& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 509 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:133:   * @param x booster_interface::msg::RobotDdsBatteryStatus object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 133: * @param x booster_interface::msg::RobotDdsBatteryStatus object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 510 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:135:  eProsima_user_DllExport bool operator!=(const RobotDdsBatteryStatus& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 135: eProsima_user_DllExport bool operator!=(const RobotDdsBatteryStatus& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 511 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:260:  typedef RobotDdsBatteryStatus type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 260: typedef RobotDdsBatteryStatus type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 512 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:262:  eProsima_user_DllExport RobotDdsBatteryStatus(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 262: eProsima_user_DllExport RobotDdsBatteryStatus();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 513 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:264:  eProsima_user_DllExport ~RobotDdsBatteryStatus() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 264: eProsima_user_DllExport ~RobotDdsBatteryStatus() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 514 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h:339:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSBATTERYSTATUS_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/RobotDdsBatteryStatus.h to 339:#endif // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_ROBOTDDSBATTERYSTATUS_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 515 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:52:#include "ImuState.h" | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 52:#include "ImuState.h". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 516 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:53:#include "MotorState.h" | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 53:#include "MotorState.h". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 517 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:138:   * @brief This function copies the value in member imu_state | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 138: * @brief This function copies the value in member imu_state. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 518 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:139:   * @param _imu_state New value to be copied in member imu_state | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 139: * @param _imu_state New value to be copied in member imu_state. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 519 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:141:  eProsima_user_DllExport void imu_state( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 141: eProsima_user_DllExport void imu_state(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 520 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:142:      const booster_interface::msg::ImuState& _imu_state); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 142: const booster_interface::msg::ImuState& _imu_state);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 521 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:145:   * @brief This function moves the value in member imu_state | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 145: * @brief This function moves the value in member imu_state. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 522 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:146:   * @param _imu_state New value to be moved in member imu_state | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 146: * @param _imu_state New value to be moved in member imu_state. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 523 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:148:  eProsima_user_DllExport void imu_state( | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 148: eProsima_user_DllExport void imu_state(. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 524 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:149:      booster_interface::msg::ImuState&& _imu_state); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 149: booster_interface::msg::ImuState&& _imu_state);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 525 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:152:   * @brief This function returns a constant reference to member imu_state | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 152: * @brief This function returns a constant reference to member imu_state. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 526 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:153:   * @return Constant reference to member imu_state | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 153: * @return Constant reference to member imu_state. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 527 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:155:  eProsima_user_DllExport const booster_interface::msg::ImuState& imu_state() | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 155: eProsima_user_DllExport const booster_interface::msg::ImuState& imu_state(). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 528 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:159:   * @brief This function returns a reference to member imu_state | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 159: * @brief This function returns a reference to member imu_state. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 529 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:160:   * @return Reference to member imu_state | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 160: * @return Reference to member imu_state. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 530 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:162:  eProsima_user_DllExport booster_interface::msg::ImuState& imu_state(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 162: eProsima_user_DllExport booster_interface::msg::ImuState& imu_state();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 531 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:170:      const std::vector&lt;booster_interface::msg::MotorState&gt;& | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 170: const std::vector&lt;booster_interface::msg::MotorState&gt;&. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 532 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:179:      std::vector&lt;booster_interface::msg::MotorState&gt;&& _motor_state_parallel); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 179: std::vector&lt;booster_interface::msg::MotorState&gt;&& _motor_state_parallel);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 533 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:186:  eProsima_user_DllExport const std::vector&lt;booster_interface::msg::MotorState&gt;& | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 186: eProsima_user_DllExport const std::vector&lt;booster_interface::msg::MotorState&gt;&. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 534 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:193:  eProsima_user_DllExport std::vector&lt;booster_interface::msg::MotorState&gt;& | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 193: eProsima_user_DllExport std::vector&lt;booster_interface::msg::MotorState&gt;&. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 535 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:202:      const std::vector&lt;booster_interface::msg::MotorState&gt;& | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 202: const std::vector&lt;booster_interface::msg::MotorState&gt;&. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 536 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:211:      std::vector&lt;booster_interface::msg::MotorState&gt;&& _motor_state_serial); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 211: std::vector&lt;booster_interface::msg::MotorState&gt;&& _motor_state_serial);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 537 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:218:  eProsima_user_DllExport const std::vector&lt;booster_interface::msg::MotorState&gt;& | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 218: eProsima_user_DllExport const std::vector&lt;booster_interface::msg::MotorState&gt;&. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 538 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:225:  eProsima_user_DllExport std::vector&lt;booster_interface::msg::MotorState&gt;& | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 225: eProsima_user_DllExport std::vector&lt;booster_interface::msg::MotorState&gt;&. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 539 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:229:  booster_interface::msg::ImuState m_imu_state; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 229: booster_interface::msg::ImuState m_imu_state;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 540 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:230:  std::vector&lt;booster_interface::msg::MotorState&gt; m_motor_state_parallel; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 230: std::vector&lt;booster_interface::msg::MotorState&gt; m_motor_state_parallel;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 541 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h:231:  std::vector&lt;booster_interface::msg::MotorState&gt; m_motor_state_serial; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/LowState.h to 231: std::vector&lt;booster_interface::msg::MotorState&gt; m_motor_state_serial;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 542 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:16: * @file MotorState.h | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 16: * @file MotorState.h. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 543 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_MOTORSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_MOTORSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 544 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_MOTORSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_MOTORSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 545 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:47:    Generated MotorState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 47: Generated MotorState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 546 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:64:#if defined(MOTORSTATE_SOURCE) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 64:#if defined(MOTORSTATE_SOURCE). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 547 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:65:#define MOTORSTATE_DllAPI __declspec(dllexport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 65:#define MOTORSTATE_DllAPI __declspec(dllexport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 548 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:67:#define MOTORSTATE_DllAPI __declspec(dllimport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 67:#define MOTORSTATE_DllAPI __declspec(dllimport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 549 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:68:#endif  // MOTORSTATE_SOURCE | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 68:#endif // MOTORSTATE_SOURCE. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 550 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:70:#define MOTORSTATE_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 70:#define MOTORSTATE_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 551 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:73:#define MOTORSTATE_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 73:#define MOTORSTATE_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 552 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:88: * @brief This class represents the structure MotorState defined by the user in | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 88: * @brief This class represents the structure MotorState defined by the user in. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 553 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:90: * @ingroup MotorState | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 90: * @ingroup MotorState. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 554 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:92:class MotorState : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 92:class MotorState : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 555 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:96:   * @param x Reference to the object booster_interface::msg::MotorState that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 96: * @param x Reference to the object booster_interface::msg::MotorState that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 556 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:99:  eProsima_user_DllExport MotorState(const MotorState& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 99: eProsima_user_DllExport MotorState(const MotorState& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 557 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:103:   * @param x Reference to the object booster_interface::msg::MotorState that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 103: * @param x Reference to the object booster_interface::msg::MotorState that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 558 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:106:  eProsima_user_DllExport MotorState(MotorState&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 106: eProsima_user_DllExport MotorState(MotorState&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 559 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:110:   * @param x Reference to the object booster_interface::msg::MotorState that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 110: * @param x Reference to the object booster_interface::msg::MotorState that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 560 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:113:  eProsima_user_DllExport MotorState& operator=(const MotorState& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 113: eProsima_user_DllExport MotorState& operator=(const MotorState& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 561 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:117:   * @param x Reference to the object booster_interface::msg::MotorState that | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 117: * @param x Reference to the object booster_interface::msg::MotorState that. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 562 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:120:  eProsima_user_DllExport MotorState& operator=(MotorState&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 120: eProsima_user_DllExport MotorState& operator=(MotorState&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 563 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:124:   * @param x booster_interface::msg::MotorState object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 124: * @param x booster_interface::msg::MotorState object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 564 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:126:  eProsima_user_DllExport bool operator==(const MotorState& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 126: eProsima_user_DllExport bool operator==(const MotorState& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 565 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:130:   * @param x booster_interface::msg::MotorState object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 130: * @param x booster_interface::msg::MotorState object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 566 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:132:  eProsima_user_DllExport bool operator!=(const MotorState& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 132: eProsima_user_DllExport bool operator!=(const MotorState& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 567 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:295:  typedef MotorState type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 295: typedef MotorState type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 568 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:297:  eProsima_user_DllExport MotorState(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 297: eProsima_user_DllExport MotorState();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 569 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:299:  eProsima_user_DllExport ~MotorState() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 299: eProsima_user_DllExport ~MotorState() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 570 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h:374:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_MOTORSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/MotorState.h to 374:#endif // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_MOTORSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 571 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:16: * @file ImuState.h | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 16: * @file ImuState.h. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 572 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 23:#ifndef _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 573 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 24:#define _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 574 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:47:    Generated ImuState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 47: Generated ImuState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 575 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:64:#if defined(IMUSTATE_SOURCE) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 64:#if defined(IMUSTATE_SOURCE). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 576 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:65:#define IMUSTATE_DllAPI __declspec(dllexport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 65:#define IMUSTATE_DllAPI __declspec(dllexport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 577 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:67:#define IMUSTATE_DllAPI __declspec(dllimport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 67:#define IMUSTATE_DllAPI __declspec(dllimport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 578 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:68:#endif  // IMUSTATE_SOURCE | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 68:#endif // IMUSTATE_SOURCE. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 579 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:70:#define IMUSTATE_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 70:#define IMUSTATE_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 580 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:73:#define IMUSTATE_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 73:#define IMUSTATE_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 581 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:88: * @brief This class represents the structure ImuState defined by the user in | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 88: * @brief This class represents the structure ImuState defined by the user in. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 582 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:90: * @ingroup ImuState | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 90: * @ingroup ImuState. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 583 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:92:class ImuState : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 92:class ImuState : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 584 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:96:   * @param x Reference to the object booster_interface::msg::ImuState that will | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 96: * @param x Reference to the object booster_interface::msg::ImuState that will. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 585 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:99:  eProsima_user_DllExport ImuState(const ImuState& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 99: eProsima_user_DllExport ImuState(const ImuState& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 586 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:103:   * @param x Reference to the object booster_interface::msg::ImuState that will | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 103: * @param x Reference to the object booster_interface::msg::ImuState that will. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 587 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:106:  eProsima_user_DllExport ImuState(ImuState&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 106: eProsima_user_DllExport ImuState(ImuState&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 588 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:110:   * @param x Reference to the object booster_interface::msg::ImuState that will | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 110: * @param x Reference to the object booster_interface::msg::ImuState that will. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 589 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:113:  eProsima_user_DllExport ImuState& operator=(const ImuState& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 113: eProsima_user_DllExport ImuState& operator=(const ImuState& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 590 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:117:   * @param x Reference to the object booster_interface::msg::ImuState that will | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 117: * @param x Reference to the object booster_interface::msg::ImuState that will. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 591 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:120:  eProsima_user_DllExport ImuState& operator=(ImuState&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 120: eProsima_user_DllExport ImuState& operator=(ImuState&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 592 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:124:   * @param x booster_interface::msg::ImuState object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 124: * @param x booster_interface::msg::ImuState object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 593 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:126:  eProsima_user_DllExport bool operator==(const ImuState& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 126: eProsima_user_DllExport bool operator==(const ImuState& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 594 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:130:   * @param x booster_interface::msg::ImuState object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 130: * @param x booster_interface::msg::ImuState object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 595 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:132:  eProsima_user_DllExport bool operator!=(const ImuState& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 132: eProsima_user_DllExport bool operator!=(const ImuState& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 596 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:212:  typedef ImuState type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 212: typedef ImuState type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 597 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:214:  eProsima_user_DllExport ImuState(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 214: eProsima_user_DllExport ImuState();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 598 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:216:  eProsima_user_DllExport ~ImuState() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 216: eProsima_user_DllExport ~ImuState() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 599 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h:291:#endif  // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/b1/ImuState.h to 291:#endif // _FAST_DDS_GENERATED_BOOSTER_INTERFACE_MSG_IMUSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 600 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:16: * @file JointState.h | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 16: * @file JointState.h. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 601 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:23:#ifndef _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_JOINTSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 23:#ifndef _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_JOINTSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 602 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:24:#define _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_JOINTSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 24:#define _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_JOINTSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 603 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:47:    Generated JointState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 47: Generated JointState is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 604 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:66:#if defined(JOINTSTATE_SOURCE) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 66:#if defined(JOINTSTATE_SOURCE). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 605 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:67:#define JOINTSTATE_DllAPI __declspec(dllexport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 67:#define JOINTSTATE_DllAPI __declspec(dllexport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 606 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:69:#define JOINTSTATE_DllAPI __declspec(dllimport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 69:#define JOINTSTATE_DllAPI __declspec(dllimport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 607 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:70:#endif  // JOINTSTATE_SOURCE | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 70:#endif // JOINTSTATE_SOURCE. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 608 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:72:#define JOINTSTATE_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 72:#define JOINTSTATE_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 609 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:75:#define JOINTSTATE_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 75:#define JOINTSTATE_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 610 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:90: * @brief This class represents the structure JointState defined by the user in | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 90: * @brief This class represents the structure JointState defined by the user in. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 611 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:92: * @ingroup JointState | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 92: * @ingroup JointState. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 612 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:94:class JointState : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 94:class JointState : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 613 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:98:   * @param x Reference to the object sensor_msgs::msg::JointState that will be | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 98: * @param x Reference to the object sensor_msgs::msg::JointState that will be. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 614 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:101:  eProsima_user_DllExport JointState(const JointState& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 101: eProsima_user_DllExport JointState(const JointState& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 615 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:105:   * @param x Reference to the object sensor_msgs::msg::JointState that will be | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 105: * @param x Reference to the object sensor_msgs::msg::JointState that will be. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 616 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:108:  eProsima_user_DllExport JointState(JointState&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 108: eProsima_user_DllExport JointState(JointState&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 617 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:112:   * @param x Reference to the object sensor_msgs::msg::JointState that will be | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 112: * @param x Reference to the object sensor_msgs::msg::JointState that will be. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 618 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:115:  eProsima_user_DllExport JointState& operator=(const JointState& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 115: eProsima_user_DllExport JointState& operator=(const JointState& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 619 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:119:   * @param x Reference to the object sensor_msgs::msg::JointState that will be | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 119: * @param x Reference to the object sensor_msgs::msg::JointState that will be. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 620 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:122:  eProsima_user_DllExport JointState& operator=(JointState&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 122: eProsima_user_DllExport JointState& operator=(JointState&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 621 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:126:   * @param x sensor_msgs::msg::JointState object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 126: * @param x sensor_msgs::msg::JointState object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 622 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:128:  eProsima_user_DllExport bool operator==(const JointState& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 128: eProsima_user_DllExport bool operator==(const JointState& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 623 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:132:   * @param x sensor_msgs::msg::JointState object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 132: * @param x sensor_msgs::msg::JointState object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 624 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:134:  eProsima_user_DllExport bool operator!=(const JointState& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 134: eProsima_user_DllExport bool operator!=(const JointState& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 625 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:264:  typedef JointState type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 264: typedef JointState type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 626 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:266:  eProsima_user_DllExport JointState(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 266: eProsima_user_DllExport JointState();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 627 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:268:  eProsima_user_DllExport ~JointState() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 268: eProsima_user_DllExport ~JointState() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 628 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h:343:#endif  // _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_JOINTSTATE_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/JointState.h to 343:#endif // _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_JOINTSTATE_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 629 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:16: * @file Imu.h | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 16: * @file Imu.h. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 630 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:23:#ifndef _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_IMU_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 23:#ifndef _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_IMU_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 631 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:24:#define _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_IMU_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 24:#define _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_IMU_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 632 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:47:    Generated Imu is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 47: Generated Imu is not compatible with current installed Fast DDS. Please, regenerate it with fastddsgen.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 633 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:68:#if defined(IMU_SOURCE) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 68:#if defined(IMU_SOURCE). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 634 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:69:#define IMU_DllAPI __declspec(dllexport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 69:#define IMU_DllAPI __declspec(dllexport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 635 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:71:#define IMU_DllAPI __declspec(dllimport) | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 71:#define IMU_DllAPI __declspec(dllimport). | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 636 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:72:#endif  // IMU_SOURCE | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 72:#endif // IMU_SOURCE. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 637 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:74:#define IMU_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 74:#define IMU_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 638 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:77:#define IMU_DllAPI | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 77:#define IMU_DllAPI. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 639 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:94: * @brief This class represents the structure Imu defined by the user in the IDL | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 94: * @brief This class represents the structure Imu defined by the user in the IDL. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 640 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:96: * @ingroup Imu | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 96: * @ingroup Imu. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 641 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:98:class Imu : public booster_eprosima::fastdds::dds::TopicDataType { | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 98:class Imu : public booster_eprosima::fastdds::dds::TopicDataType {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 642 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:102:   * @param x Reference to the object sensor_msgs::msg::Imu that will be copied. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 102: * @param x Reference to the object sensor_msgs::msg::Imu that will be copied.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 643 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:104:  eProsima_user_DllExport Imu(const Imu& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 104: eProsima_user_DllExport Imu(const Imu& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 644 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:108:   * @param x Reference to the object sensor_msgs::msg::Imu that will be copied. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 108: * @param x Reference to the object sensor_msgs::msg::Imu that will be copied.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 645 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:110:  eProsima_user_DllExport Imu(Imu&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 110: eProsima_user_DllExport Imu(Imu&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 646 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:114:   * @param x Reference to the object sensor_msgs::msg::Imu that will be copied. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 114: * @param x Reference to the object sensor_msgs::msg::Imu that will be copied.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 647 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:116:  eProsima_user_DllExport Imu& operator=(const Imu& x); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 116: eProsima_user_DllExport Imu& operator=(const Imu& x);. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 648 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:120:   * @param x Reference to the object sensor_msgs::msg::Imu that will be copied. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 120: * @param x Reference to the object sensor_msgs::msg::Imu that will be copied.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 649 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:122:  eProsima_user_DllExport Imu& operator=(Imu&& x) noexcept; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 122: eProsima_user_DllExport Imu& operator=(Imu&& x) noexcept;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 650 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:126:   * @param x sensor_msgs::msg::Imu object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 126: * @param x sensor_msgs::msg::Imu object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 651 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:128:  eProsima_user_DllExport bool operator==(const Imu& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 128: eProsima_user_DllExport bool operator==(const Imu& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 652 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:132:   * @param x sensor_msgs::msg::Imu object to compare. | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 132: * @param x sensor_msgs::msg::Imu object to compare.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 653 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:134:  eProsima_user_DllExport bool operator!=(const Imu& x) const; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 134: eProsima_user_DllExport bool operator!=(const Imu& x) const;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 654 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:351:  typedef Imu type; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 351: typedef Imu type;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 655 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:353:  eProsima_user_DllExport Imu(); | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 353: eProsima_user_DllExport Imu();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 656 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:355:  eProsima_user_DllExport ~Imu() override; | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 355: eProsima_user_DllExport ~Imu() override;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 657 | /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h:430:#endif  // _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_IMU_H_ | Configuration field | Sets /home/member1/robot_project/booster_t2/sdk/booster_robotics_sdk/include/booster/idl/sensor_msgs/Imu.h to 430:#endif // _FAST_DDS_GENERATED_SENSOR_MSGS_MSG_IMU_H_. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-4e8ad8849d03d6"></a>

#### 10.765 Booster_T2/docs/section05/vision_api.txt

- Package and format — · text · mode depends on caller. 470 lines.
- Role vision api — Project engineering documentation.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  
    2  ---------------- vision_api.hpp ----------------
    3  #pragma once
    4  
    5  #include <string>
    6  #include <vector>
    7  #include <booster/third_party/nlohmann_json/json.hpp>
    8  
    9  namespace booster {
   10  namespace robot {
   11  namespace vision {
   12  
   13  /** @brief Vision-detection RPC identifiers. */
   14  enum class VisionApiId {
   15      kStartVisionService = 3000, ///< Start object or face detection.
   16      kStopVisionService = 3001,  ///< Stop the active vision service.
   17      kGetDetectionObject = 3002  ///< Retrieve the latest detected objects.
   18  };
   19  
   20  /**
   21   * @brief Options for starting object/face detection.
   22   * @note Supported model: K1 | T1
   23   * @note Vision detection is limited to supported K1 editions and is disabled
   24   * on K1 Geek in the current platform configuration.
   25   */
   26  class StartVisionServiceParameter {
   27  public:
   28      /** @brief Constructs all optional outputs disabled. */
   29      StartVisionServiceParameter() = default;
   30      /** @brief Constructs explicit position, color and face-output options. */
   31      StartVisionServiceParameter(bool pos, bool color, bool face) :
   32          enable_position_(pos), enable_color_(color), enable_face_detection_(face) {
   33      }
   34  
   35      /** @brief Loads options from JSON. */
   36      void FromJson(const nlohmann::json &json) {
   37          if (json.contains("enable_position")) enable_position_ = json["enable_position"];
   38          if (json.contains("enable_color")) enable_color_ = json["enable_color"];
   39          if (json.contains("enable_face_detection")) enable_face_detection_ = json["enable_face_detection"];
   40      }
   41  
   42      /** @brief Serializes options to JSON. */
   43      nlohmann::json ToJson() const {
   44          nlohmann::json json;
   45          json["enable_position"] = enable_position_;
   46          json["enable_color"] = enable_color_;
   47          json["enable_face_detection"] = enable_face_detection_;
   48          return json;
   49      }
   50  
   51  public:
   52      bool enable_position_ = false;
   53      bool enable_color_ = false;
   54      bool enable_face_detection_ = false;
   55  };
   56  
   57  /** @brief Parameters controlling the central image focus region. */
   58  class GetDetectionObjectParameter {
   59  public:
   60      GetDetectionObjectParameter() = default;
   61      explicit GetDetectionObjectParameter(float ratio) :
   62          focus_ratio_(ratio) {
   63      }
   64  
   65      /** @brief Loads `focus_ratio` from JSON. */
   66      void FromJson(const nlohmann::json &json) {
   67          if (json.contains("focus_ratio")) focus_ratio_ = json["focus_ratio"];
   68      }
   69  
   70      /** @brief Serializes this parameter to JSON. */
   71      nlohmann::json ToJson() const {
   72          nlohmann::json json;
   73          json["focus_ratio"] = focus_ratio_;
   74          return json;
   75      }
   76  
   77  public:
   78      float focus_ratio_ = 0.33f;
   79  };
   80  
   81  /** @brief One vision detection with image bounds and optional 3D/color data. */
   82  class DetectResults {
   83  public:
   84      DetectResults() = default;
   85  
   86      /** @brief Loads a detection result from JSON. */
   87      void FromJson(const nlohmann::json &json) {
   88          if (json.contains("xmin")) xmin_ = json["xmin"];
   89          if (json.contains("ymin")) ymin_ = json["ymin"];
   90          if (json.contains("xmax")) xmax_ = json["xmax"];
   91          if (json.contains("ymax")) ymax_ = json["ymax"];
   92  
   93          if (json.contains("position")) position_ = json["position"].get<std::vector<float>>();
   94          if (json.contains("tag")) tag_ = json["tag"];
   95          if (json.contains("conf")) conf_ = json["conf"];
   96          if (json.contains("rgb_mean")) rgb_mean_ = json["rgb_mean"].get<std::vector<int32_t>>();
   97      }
   98  
   99      /** @brief Serializes this detection result to JSON. */
  100      nlohmann::json ToJson() const {
  101          nlohmann::json json;
  102          json["xmin"] = xmin_;
  103          json["ymin"] = ymin_;
  104          json["xmax"] = xmax_;
  105          json["ymax"] = ymax_;
  106          json["position"] = position_;
  107          json["tag"] = tag_;
  108          json["conf"] = conf_;
  109          json["rgb_mean"] = rgb_mean_;
  110          return json;
  111      }
  112  
  113  public:
  114      int64_t xmin_ = 0;
  115      int64_t ymin_ = 0;
  116      int64_t xmax_ = 0;
  117      int64_t ymax_ = 0;
  118      std::vector<float> position_;
  119      std::string tag_;
  120      float conf_ = 0.0f;
  121      std::vector<int32_t> rgb_mean_;
  122  };
  123  
  124  }
  125  }
  126  } // namespace booster::robot::vision
  127  
  128  ---------------- vision_client.hpp ----------------
  129  #pragma once
  130  
  131  #include <memory>
  132  #include <vector>
  133  #include <string>
  134  
  135  #include <booster/robot/rpc/rpc_client.hpp>
  136  #include "vision_api.hpp"
  137  
  138  namespace booster {
  139  namespace robot {
  140  namespace vision {
  141  
  142  /**
  143   * @brief Client for the optional object/face detection service.
  144   * @note Supported model: K1 | T1
  145   * @note The detection service is limited to non-Geek K1 deployments and is
  146   * disabled on K1 Geek in the current platform configuration.
  147   */
  148  class VisionClient {
  149  public:
  150      VisionClient() = default;
  151      ~VisionClient() = default;
  152  
  153      /** @brief Connects to the default vision service. */
  154      void Init();
  155      /** @brief Connects to a named robot's vision service. */
  156      void Init(const std::string &robot_name);
  157  
  158      /** @brief Sends a vision request without returning a body. */
  159      int32_t SendApiRequest(VisionApiId api_id, const std::string &param);
  160      /** @brief Sends a vision request and stores the raw response. */
  161      int32_t SendApiRequestWithResponse(VisionApiId api_id, const std::string &param, Response &resp);
  162  
  163      /**
  164       * @brief Starts vision detection with the requested output features.
  165       */
  166      int32_t StartVisionService(bool enable_position, bool enable_color, bool enable_face_detection) {
  167          StartVisionServiceParameter param_obj(enable_position, enable_color, enable_face_detection);
  168          std::string param = param_obj.ToJson().dump();
  169          return SendApiRequest(VisionApiId::kStartVisionService, param);
  170      }
  171  
  172      /**
  173       * @brief Stops vision detection and releases its inference resources.
  174       */
  175      int32_t StopVisionService() {
  176          return SendApiRequest(VisionApiId::kStopVisionService, "{}");
  177      }
  178  
  179      /**
  180       * @brief Gets the latest detected objects.
  181       * @param objects Receives the parsed detection list.
  182       * @param ratio Focus-region ratio; defaults to 0.33.
  183       * @return 0 on success, a service status on RPC failure, or -1 on malformed JSON.
  184       */
  185      int32_t GetDetectionObject(std::vector<DetectResults> &objects, float ratio = 0.33f) {
  186          GetDetectionObjectParameter detect_param(ratio);
  187          std::string param = detect_param.ToJson().dump();
  188  
  189          Response resp;
  190          int32_t ret = SendApiRequestWithResponse(VisionApiId::kGetDetectionObject, param, resp);
  191  
  192          if (ret != 0) {
  193              return ret;
  194          }
  195  
  196          try {
  197              nlohmann::json body_json = nlohmann::json::parse(resp.GetBody());
  198              objects.clear();
  199  
  200              if (body_json.is_array()) {
  201                  for (const auto &item_json : body_json) {
  202                      DetectResults item;
  203                      item.FromJson(item_json);
  204                      objects.push_back(item);
  205                  }
  206              } else if (body_json.contains("objects") && body_json["objects"].is_array()) {
  207                  for (const auto &item_json : body_json["objects"]) {
  208                      DetectResults item;
  209                      item.FromJson(item_json);
  210                      objects.push_back(item);
  211                  }
  212              }
  213          } catch (const std::exception &e) {
  214              return -1;
  215          }
  216  
  217          return 0;
  218      }
  219  
  220  private:
  221      std::shared_ptr<RpcClient> rpc_client_;
  222  };
  223  
  224  }
  225  }
  226  } // namespace booster::robot::vision
  227  
  228  ---------------- handeye_calib_api.hpp ----------------
  229  #pragma once
  230  
  231  #include <exception>
  232  #include <string>
  233  
  234  #include <booster/third_party/nlohmann_json/json.hpp>
  235  
  236  namespace booster {
  237  namespace robot {
  238  namespace vision {
  239  
  240  /** @brief Hand-eye calibration RPC identifiers. */
  241  enum class HandEyeCalibApiId {
  242      kStartCalibration = 3100, ///< Start a hand-eye calibration job.
  243      kStopCalibration = 3101,  ///< Stop the active calibration job.
  244      kGetStatus = 3102,        ///< Query calibration progress and state.
  245      kGetResult = 3103,        ///< Retrieve the calibration result.
  246      kApplyResult = 3104,      ///< Apply a completed calibration result.
  247  };
  248  
  249  /**
  250   * @brief Parameters for a camera/robot hand-eye calibration run.
  251   * @note Supported model: K1 | T1 | T2
  252   * @note Requires the auto-hand-eye service and a compatible head camera.
  253   */
  254  class StartHandEyeCalibParameter {
  255  public:
  256      StartHandEyeCalibParameter() = default;
  257  
  258      /** @brief Loads optional calibration settings from JSON. */
  259      void FromJson(const nlohmann::json &json) {
  260          if (json.contains("publish_feedback") && !json["publish_feedback"].is_null()) publish_feedback_ = json["publish_feedback"];
  261          if (json.contains("square_size_m") && !json["square_size_m"].is_null()) square_size_m_ = json["square_size_m"];
  262      }
  263  
  264      /** @brief Serializes calibration settings to JSON. */
  265      nlohmann::json ToJson() const {
  266          nlohmann::json json;
  267          json["publish_feedback"] = publish_feedback_;
  268          if (square_size_m_ > 0.0) json["square_size_m"] = square_size_m_;
  269          return json;
  270      }
  271  
  272  public:
  273      bool publish_feedback_ = true;
  274      double square_size_m_ = 0.0;
  275  };
  276  
  277  /** @brief Progress and state snapshot for a calibration job. */
  278  class HandEyeCalibStatus {
  279  public:
  280      HandEyeCalibStatus() = default;
  281  
  282      /** @brief Loads status fields from a service response. */
  283      void FromJson(const nlohmann::json &json) {
  284          if (json.contains("status")) status_ = json["status"];
  285          if (json.contains("job_id") && !json["job_id"].is_null()) job_id_ = json["job_id"];
  286          if (json.contains("stage") && !json["stage"].is_null()) stage_ = json["stage"];
  287          if (json.contains("started_at") && !json["started_at"].is_null()) started_at_ = json["started_at"];
  288          if (json.contains("finished_at") && !json["finished_at"].is_null()) finished_at_ = json["finished_at"];
  289          if (json.contains("progress") && !json["progress"].is_null()) progress_ = json["progress"].get<double>();
  290          if (json.contains("stage2_done") && !json["stage2_done"].is_null()) stage2_done_ = json["stage2_done"].get<int>();
  291          if (json.contains("stage2_total") && !json["stage2_total"].is_null()) stage2_total_ = json["stage2_total"].get<int>();
  292          if (json.contains("stage3_done") && !json["stage3_done"].is_null()) stage3_done_ = json["stage3_done"].get<int>();
  293          if (json.contains("stage3_total") && !json["stage3_total"].is_null()) stage3_total_ = json["stage3_total"].get<int>();
  294          if (json.contains("error") && !json["error"].is_null()) error_json_ = json["error"].dump();
  295      }
  296  
  297      /** @brief Serializes status fields to JSON. */
  298      nlohmann::json ToJson() const {
  299          nlohmann::json json;
  300          json["status"] = status_;
  301          json["job_id"] = job_id_;
  302          json["stage"] = stage_;
  303          json["started_at"] = started_at_;
  304          json["finished_at"] = finished_at_;
  305          json["progress"] = progress_;
  306          json["stage2_done"] = stage2_done_;
  307          json["stage2_total"] = stage2_total_;
  308          json["stage3_done"] = stage3_done_;
  309          json["stage3_total"] = stage3_total_;
  310          if (!error_json_.empty()) json["error"] = nlohmann::json::parse(error_json_);
  311          return json;
  312      }
  313  
  314  public:
  315      std::string status_;
  316      std::string job_id_;
  317      std::string stage_;
  318      std::string started_at_;
  319      std::string finished_at_;
  320      double progress_ = 0.0;
  321      int stage2_done_ = 0;
  322      int stage2_total_ = 0;
  323      int stage3_done_ = 0;
  324      int stage3_total_ = 0;
  325      std::string error_json_;
  326  };
  327  
  328  /** @brief Calibration result, quality metrics and optional error details. */
  329  class HandEyeCalibResult {
  330  public:
  331      HandEyeCalibResult() = default;
  332  
  333      /** @brief Loads a result response from JSON. */
  334      void FromJson(const nlohmann::json &json) {
  335          if (json.contains("status")) status_ = json["status"];
  336          if (json.contains("job_id") && !json["job_id"].is_null()) job_id_ = json["job_id"];
  337          if (json.contains("summary") && !json["summary"].is_null()) summary_ = json["summary"];
  338          if (json.contains("result") && !json["result"].is_null()) result_json_ = json["result"].dump();
  339          if (json.contains("result") && json["result"].is_object()
  340              && json["result"].contains("rms_px") && !json["result"]["rms_px"].is_null()) {
  341              reprojection_error_px_ = json["result"]["rms_px"].get<double>();
  342          }
  343          if (json.contains("reprojection_error_px") && !json["reprojection_error_px"].is_null()) {
  344              reprojection_error_px_ = json["reprojection_error_px"].get<double>();
  345          }
  346          if (json.contains("progress") && !json["progress"].is_null()) progress_ = json["progress"].get<double>();
  347          if (json.contains("stage2_done") && !json["stage2_done"].is_null()) stage2_done_ = json["stage2_done"].get<int>();
  348          if (json.contains("stage2_total") && !json["stage2_total"].is_null()) stage2_total_ = json["stage2_total"].get<int>();
  349          if (json.contains("stage3_done") && !json["stage3_done"].is_null()) stage3_done_ = json["stage3_done"].get<int>();
  350          if (json.contains("stage3_total") && !json["stage3_total"].is_null()) stage3_total_ = json["stage3_total"].get<int>();
  351          if (json.contains("error") && !json["error"].is_null()) error_json_ = json["error"].dump();
  352      }
  353  
  354      /** @brief Serializes the result to JSON. */
  355      nlohmann::json ToJson() const {
  356          nlohmann::json json;
  357          json["status"] = status_;
  358          json["job_id"] = job_id_;
  359          json["summary"] = summary_;
  360          json["reprojection_error_px"] = reprojection_error_px_;
  361          json["progress"] = progress_;
  362          json["stage2_done"] = stage2_done_;
  363          json["stage2_total"] = stage2_total_;
  364          json["stage3_done"] = stage3_done_;
  365          json["stage3_total"] = stage3_total_;
  366          if (!result_json_.empty()) json["result"] = nlohmann::json::parse(result_json_);
  367          if (!error_json_.empty()) json["error"] = nlohmann::json::parse(error_json_);
  368          return json;
  369      }
  370  
  371  public:
  372      std::string status_;
  373      std::string job_id_;
  374      std::string summary_;
  375      std::string result_json_;
  376      double reprojection_error_px_ = 0.0;
  377      double progress_ = 0.0;
  378      int stage2_done_ = 0;
  379      int stage2_total_ = 0;
  380      int stage3_done_ = 0;
  381      int stage3_total_ = 0;
  382      std::string error_json_;
  383  };
  384  
  385  /** @brief Result of applying calibrated camera extrinsics. */
  386  class HandEyeCalibApplyResult {
  387  public:
  388      HandEyeCalibApplyResult() = default;
  389  
  390      /** @brief Loads apply status from JSON. */
  391      void FromJson(const nlohmann::json &json) {
  392          if (json.contains("status")) status_ = json["status"];
  393          if (json.contains("applied_path") && !json["applied_path"].is_null()) applied_path_ = json["applied_path"];
  394          if (json.contains("error") && !json["error"].is_null()) error_json_ = json["error"].dump();
  395      }
  396  
  397      /** @brief Serializes apply status to JSON. */
  398      nlohmann::json ToJson() const {
  399          nlohmann::json json;
  400          json["status"] = status_;
  401          json["applied_path"] = applied_path_;
  402          if (!error_json_.empty()) json["error"] = nlohmann::json::parse(error_json_);
  403          return json;
  404      }
  405  
  406  public:
  407      std::string status_;
  408      std::string applied_path_;
  409      std::string error_json_;
  410  };
  411  
  412  }
  413  }
  414  } // namespace booster::robot::vision
  415  
  416  ---------------- handeye_calib_client.hpp ----------------
  417  #pragma once
  418  
  419  #include <memory>
  420  #include <string>
  421  
  422  #include <booster/robot/rpc/rpc_client.hpp>
  423  
  424  #include "handeye_calib_api.hpp"
  425  
  426  namespace booster {
  427  namespace robot {
  428  namespace vision {
  429  
  430  /**
  431   * @brief Client for the optional auto hand-eye calibration service.
  432   * @note Supported model: K1 | T1 | T2
  433   * @note Requires a compatible camera.
  434   */
  435  class HandEyeCalibClient {
  436  public:
  437      HandEyeCalibClient() = default;
  438      ~HandEyeCalibClient() = default;
  439  
  440      /** @brief Connects to the default calibration service. */
  441      void Init();
  442      /** @brief Connects to a named robot's calibration service. */
  443      void Init(const std::string &robot_name);
  444  
  445      /** @brief Sends a calibration request without parsing a response body. */
  446      int32_t SendApiRequest(HandEyeCalibApiId api_id, const std::string &param);
  447      /** @brief Sends a calibration request and stores the raw response. */
  448      int32_t SendApiRequestWithResponse(
  449          HandEyeCalibApiId api_id,
  450          const std::string &param,
  451          Response &resp);
  452  
  453      /** @brief Starts a calibration job. */
  454      int32_t StartCalibration(const StartHandEyeCalibParameter &param);
  455      /** @brief Stops the active calibration job. */
  456      int32_t StopCalibration();
  457      /** @brief Gets the active job status. */
  458      int32_t GetStatus(HandEyeCalibStatus &status);
  459      /** @brief Gets the most recent calibration result. */
  460      int32_t GetResult(HandEyeCalibResult &result);
  461      /** @brief Applies the most recent result to camera extrinsics. */
  462      int32_t ApplyResult(HandEyeCalibApplyResult &result);
  463  
  464  private:
  465      std::shared_ptr<RpcClient> rpc_client_;
  466  };
  467  
  468  }
  469  }
  470  } // namespace booster::robot::vision
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2 | ---------------- vision_api.hpp ---------------- | Statement / continuation | Contributes ---------------- vision_api.hpp ---------------- to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | namespace vision { | Statement / continuation | Contributes namespace vision { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | /** @brief Vision-detection RPC identifiers. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | enum class VisionApiId { | Statement / continuation | Contributes enum class VisionApiId { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | kStartVisionService = 3000, ///&lt; Start object or face detection. | Configuration field | Sets kStartVisionService to 3000, ///&lt; Start object or face detection.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | kStopVisionService = 3001,  ///&lt; Stop the active vision service. | Configuration field | Sets kStopVisionService to 3001, ///&lt; Stop the active vision service.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | kGetDetectionObject = 3002  ///&lt; Retrieve the latest detected objects. | Configuration field | Sets kGetDetectionObject to 3002 ///&lt; Retrieve the latest detected objects.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | * @brief Options for starting object/face detection. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | * @note Vision detection is limited to supported K1 editions and is disabled | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | * on K1 Geek in the current platform configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | class StartVisionServiceParameter { | Statement / continuation | Contributes class StartVisionServiceParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | /** @brief Constructs all optional outputs disabled. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | StartVisionServiceParameter() = default; | Statement / continuation | Contributes StartVisionServiceParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | /** @brief Constructs explicit position, color and face-output options. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | StartVisionServiceParameter(bool pos, bool color, bool face) : | Statement / continuation | Contributes StartVisionServiceParameter(bool pos, bool color, bool face) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | enable_position_(pos), enable_color_(color), enable_face_detection_(face) { | Statement / continuation | Contributes enable_position_(pos), enable_color_(color), enable_face_detection_(face) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | /** @brief Loads options from JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | void FromJson(const nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(const nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | if (json.contains("enable_position")) enable_position_ = json["enable_position"]; | Statement / continuation | Contributes if (json.contains("enable_position")) enable_position_ = json["enable_position"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | if (json.contains("enable_color")) enable_color_ = json["enable_color"]; | Statement / continuation | Contributes if (json.contains("enable_color")) enable_color_ = json["enable_color"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | if (json.contains("enable_face_detection")) enable_face_detection_ = json["enable_face_detection"]; | Statement / continuation | Contributes if (json.contains("enable_face_detection")) enable_face_detection_ = json["enable_face_detection"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | /** @brief Serializes options to JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | json["enable_position"] = enable_position_; | Statement / continuation | Contributes json["enable_position"] = enable_position_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | json["enable_color"] = enable_color_; | Statement / continuation | Contributes json["enable_color"] = enable_color_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | json["enable_face_detection"] = enable_face_detection_; | Statement / continuation | Contributes json["enable_face_detection"] = enable_face_detection_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | bool enable_position_ = false; | Statement / continuation | Contributes bool enable_position_ = false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | bool enable_color_ = false; | Statement / continuation | Contributes bool enable_color_ = false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | bool enable_face_detection_ = false; | Statement / continuation | Contributes bool enable_face_detection_ = false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | /** @brief Parameters controlling the central image focus region. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | class GetDetectionObjectParameter { | Statement / continuation | Contributes class GetDetectionObjectParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | GetDetectionObjectParameter() = default; | Statement / continuation | Contributes GetDetectionObjectParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | explicit GetDetectionObjectParameter(float ratio) : | Statement / continuation | Contributes explicit GetDetectionObjectParameter(float ratio) : to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | focus_ratio_(ratio) { | Statement / continuation | Contributes focus_ratio_(ratio) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | /** @brief Loads `focus_ratio` from JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | void FromJson(const nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(const nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | if (json.contains("focus_ratio")) focus_ratio_ = json["focus_ratio"]; | Statement / continuation | Contributes if (json.contains("focus_ratio")) focus_ratio_ = json["focus_ratio"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | /** @brief Serializes this parameter to JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 71 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | json["focus_ratio"] = focus_ratio_; | Statement / continuation | Contributes json["focus_ratio"] = focus_ratio_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | float focus_ratio_ = 0.33f; | Statement / continuation | Contributes float focus_ratio_ = 0.33f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | /** @brief One vision detection with image bounds and optional 3D/color data. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | class DetectResults { | Statement / continuation | Contributes class DetectResults { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | DetectResults() = default; | Statement / continuation | Contributes DetectResults() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | /** @brief Loads a detection result from JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 | void FromJson(const nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(const nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | if (json.contains("xmin")) xmin_ = json["xmin"]; | Statement / continuation | Contributes if (json.contains("xmin")) xmin_ = json["xmin"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | if (json.contains("ymin")) ymin_ = json["ymin"]; | Statement / continuation | Contributes if (json.contains("ymin")) ymin_ = json["ymin"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | if (json.contains("xmax")) xmax_ = json["xmax"]; | Statement / continuation | Contributes if (json.contains("xmax")) xmax_ = json["xmax"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | if (json.contains("ymax")) ymax_ = json["ymax"]; | Statement / continuation | Contributes if (json.contains("ymax")) ymax_ = json["ymax"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | if (json.contains("position")) position_ = json["position"].get&lt;std::vector&lt;float&gt;&gt;(); | Statement / continuation | Contributes if (json.contains("position")) position_ = json["position"].get&lt;std::vector&lt;float&gt;&gt;(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | if (json.contains("tag")) tag_ = json["tag"]; | Statement / continuation | Contributes if (json.contains("tag")) tag_ = json["tag"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | if (json.contains("conf")) conf_ = json["conf"]; | Statement / continuation | Contributes if (json.contains("conf")) conf_ = json["conf"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | if (json.contains("rgb_mean")) rgb_mean_ = json["rgb_mean"].get&lt;std::vector&lt;int32_t&gt;&gt;(); | Statement / continuation | Contributes if (json.contains("rgb_mean")) rgb_mean_ = json["rgb_mean"].get&lt;std::vector&lt;int32_t&gt;&gt;(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | /** @brief Serializes this detection result to JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | json["xmin"] = xmin_; | Statement / continuation | Contributes json["xmin"] = xmin_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | json["ymin"] = ymin_; | Statement / continuation | Contributes json["ymin"] = ymin_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | json["xmax"] = xmax_; | Statement / continuation | Contributes json["xmax"] = xmax_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | json["ymax"] = ymax_; | Statement / continuation | Contributes json["ymax"] = ymax_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | json["position"] = position_; | Statement / continuation | Contributes json["position"] = position_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | json["tag"] = tag_; | Statement / continuation | Contributes json["tag"] = tag_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | json["conf"] = conf_; | Statement / continuation | Contributes json["conf"] = conf_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | json["rgb_mean"] = rgb_mean_; | Statement / continuation | Contributes json["rgb_mean"] = rgb_mean_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | int64_t xmin_ = 0; | Statement / continuation | Contributes int64_t xmin_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | int64_t ymin_ = 0; | Statement / continuation | Contributes int64_t ymin_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | int64_t xmax_ = 0; | Statement / continuation | Contributes int64_t xmax_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | int64_t ymax_ = 0; | Statement / continuation | Contributes int64_t ymax_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | std::vector&lt;float&gt; position_; | Configuration field | Sets std to :vector&lt;float&gt; position_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | std::string tag_; | Configuration field | Sets std to :string tag_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | float conf_ = 0.0f; | Statement / continuation | Contributes float conf_ = 0.0f; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | std::vector&lt;int32_t&gt; rgb_mean_; | Configuration field | Sets std to :vector&lt;int32_t&gt; rgb_mean_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | } // namespace booster::robot::vision | Statement / continuation | Contributes } // namespace booster::robot::vision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | ---------------- vision_client.hpp ---------------- | Statement / continuation | Contributes ---------------- vision_client.hpp ---------------- to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 132 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 133 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | #include &lt;booster/robot/rpc/rpc_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/rpc_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 136 | #include "vision_api.hpp" | Preprocessor directive | Applies #include "vision_api.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | namespace vision { | Statement / continuation | Contributes namespace vision { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 143 | * @brief Client for the optional object/face detection service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 144 | * @note Supported model: K1 \| T1 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 145 | * @note The detection service is limited to non-Geek K1 deployments and is | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 146 | * disabled on K1 Geek in the current platform configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 147 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 148 | class VisionClient { | Statement / continuation | Contributes class VisionClient { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | VisionClient() = default; | Statement / continuation | Contributes VisionClient() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | ~VisionClient() = default; | Statement / continuation | Contributes ~VisionClient() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | /** @brief Connects to the default vision service. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | void Init(); | Statement / continuation | Contributes void Init(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | /** @brief Connects to a named robot's vision service. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 156 | void Init(const std::string &robot_name); | Statement / continuation | Contributes void Init(const std::string &robot_name); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | /** @brief Sends a vision request without returning a body. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 159 | int32_t SendApiRequest(VisionApiId api_id, const std::string &param); | Statement / continuation | Contributes int32_t SendApiRequest(VisionApiId api_id, const std::string &param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | /** @brief Sends a vision request and stores the raw response. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 161 | int32_t SendApiRequestWithResponse(VisionApiId api_id, const std::string &param, Response &resp); | Statement / continuation | Contributes int32_t SendApiRequestWithResponse(VisionApiId api_id, const std::string &param, Response &resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 164 | * @brief Starts vision detection with the requested output features. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 165 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 166 | int32_t StartVisionService(bool enable_position, bool enable_color, bool enable_face_detection) { | Statement / continuation | Contributes int32_t StartVisionService(bool enable_position, bool enable_color, bool enable_face_detection) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | StartVisionServiceParameter param_obj(enable_position, enable_color, enable_face_detection); | Statement / continuation | Contributes StartVisionServiceParameter param_obj(enable_position, enable_color, enable_face_detection); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | std::string param = param_obj.ToJson().dump(); | Configuration field | Sets std to :string param = param_obj.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | return SendApiRequest(VisionApiId::kStartVisionService, param); | Statement / continuation | Contributes return SendApiRequest(VisionApiId::kStartVisionService, param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 173 | * @brief Stops vision detection and releases its inference resources. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | int32_t StopVisionService() { | Statement / continuation | Contributes int32_t StopVisionService() { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | return SendApiRequest(VisionApiId::kStopVisionService, "{}"); | Statement / continuation | Contributes return SendApiRequest(VisionApiId::kStopVisionService, "{}"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 180 | * @brief Gets the latest detected objects. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 181 | * @param objects Receives the parsed detection list. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 182 | * @param ratio Focus-region ratio; defaults to 0.33. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 183 | * @return 0 on success, a service status on RPC failure, or -1 on malformed JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 184 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 185 | int32_t GetDetectionObject(std::vector&lt;DetectResults&gt; &objects, float ratio = 0.33f) { | Statement / continuation | Contributes int32_t GetDetectionObject(std::vector&lt;DetectResults&gt; &objects, float ratio = 0.33f) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | GetDetectionObjectParameter detect_param(ratio); | Statement / continuation | Contributes GetDetectionObjectParameter detect_param(ratio); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | std::string param = detect_param.ToJson().dump(); | Configuration field | Sets std to :string param = detect_param.ToJson().dump();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | Response resp; | Statement / continuation | Contributes Response resp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | int32_t ret = SendApiRequestWithResponse(VisionApiId::kGetDetectionObject, param, resp); | Statement / continuation | Contributes int32_t ret = SendApiRequestWithResponse(VisionApiId::kGetDetectionObject, param, resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | if (ret != 0) { | Statement / continuation | Contributes if (ret != 0) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | return ret; | Statement / continuation | Contributes return ret; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | try { | Statement / continuation | Contributes try { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | nlohmann::json body_json = nlohmann::json::parse(resp.GetBody()); | Configuration field | Sets nlohmann to :json body_json = nlohmann::json::parse(resp.GetBody());. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | objects.clear(); | Statement / continuation | Contributes objects.clear(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | if (body_json.is_array()) { | Statement / continuation | Contributes if (body_json.is_array()) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | for (const auto &item_json : body_json) { | Statement / continuation | Contributes for (const auto &item_json : body_json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | DetectResults item; | Statement / continuation | Contributes DetectResults item; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | item.FromJson(item_json); | Statement / continuation | Contributes item.FromJson(item_json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | objects.push_back(item); | Statement / continuation | Contributes objects.push_back(item); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 | } else if (body_json.contains("objects") && body_json["objects"].is_array()) { | Statement / continuation | Contributes } else if (body_json.contains("objects") && body_json["objects"].is_array()) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | for (const auto &item_json : body_json["objects"]) { | Statement / continuation | Contributes for (const auto &item_json : body_json["objects"]) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | DetectResults item; | Statement / continuation | Contributes DetectResults item; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | item.FromJson(item_json); | Statement / continuation | Contributes item.FromJson(item_json); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | objects.push_back(item); | Statement / continuation | Contributes objects.push_back(item); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 | } catch (const std::exception &e) { | Statement / continuation | Contributes } catch (const std::exception &e) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | return -1; | Statement / continuation | Contributes return -1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | return 0; | Statement / continuation | Contributes return 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | std::shared_ptr&lt;RpcClient&gt; rpc_client_; | Configuration field | Sets std to :shared_ptr&lt;RpcClient&gt; rpc_client_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | } // namespace booster::robot::vision | Statement / continuation | Contributes } // namespace booster::robot::vision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | ---------------- handeye_calib_api.hpp ---------------- | Statement / continuation | Contributes ---------------- handeye_calib_api.hpp ---------------- to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | #include &lt;exception&gt; | Preprocessor directive | Applies #include &lt;exception&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 232 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/third_party/nlohmann_json/json.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | namespace vision { | Statement / continuation | Contributes namespace vision { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | /** @brief Hand-eye calibration RPC identifiers. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 241 | enum class HandEyeCalibApiId { | Statement / continuation | Contributes enum class HandEyeCalibApiId { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | kStartCalibration = 3100, ///&lt; Start a hand-eye calibration job. | Configuration field | Sets kStartCalibration to 3100, ///&lt; Start a hand-eye calibration job.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | kStopCalibration = 3101,  ///&lt; Stop the active calibration job. | Configuration field | Sets kStopCalibration to 3101, ///&lt; Stop the active calibration job.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | kGetStatus = 3102,        ///&lt; Query calibration progress and state. | Configuration field | Sets kGetStatus to 3102, ///&lt; Query calibration progress and state.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | kGetResult = 3103,        ///&lt; Retrieve the calibration result. | Configuration field | Sets kGetResult to 3103, ///&lt; Retrieve the calibration result.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | kApplyResult = 3104,      ///&lt; Apply a completed calibration result. | Configuration field | Sets kApplyResult to 3104, ///&lt; Apply a completed calibration result.. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 250 | * @brief Parameters for a camera/robot hand-eye calibration run. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 251 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 252 | * @note Requires the auto-hand-eye service and a compatible head camera. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 253 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 254 | class StartHandEyeCalibParameter { | Statement / continuation | Contributes class StartHandEyeCalibParameter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | StartHandEyeCalibParameter() = default; | Statement / continuation | Contributes StartHandEyeCalibParameter() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | /** @brief Loads optional calibration settings from JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 259 | void FromJson(const nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(const nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | if (json.contains("publish_feedback") && !json["publish_feedback"].is_null()) publish_feedback_ = json["publish_feedback"]; | Statement / continuation | Contributes if (json.contains("publish_feedback") && !json["publish_feedback"].is_null()) publish_feedback_ = json["publish_feedback"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | if (json.contains("square_size_m") && !json["square_size_m"].is_null()) square_size_m_ = json["square_size_m"]; | Statement / continuation | Contributes if (json.contains("square_size_m") && !json["square_size_m"].is_null()) square_size_m_ = json["square_size_m"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | /** @brief Serializes calibration settings to JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 265 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | json["publish_feedback"] = publish_feedback_; | Statement / continuation | Contributes json["publish_feedback"] = publish_feedback_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | if (square_size_m_ &gt; 0.0) json["square_size_m"] = square_size_m_; | Statement / continuation | Contributes if (square_size_m_ &gt; 0.0) json["square_size_m"] = square_size_m_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | bool publish_feedback_ = true; | Statement / continuation | Contributes bool publish_feedback_ = true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | double square_size_m_ = 0.0; | Statement / continuation | Contributes double square_size_m_ = 0.0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | /** @brief Progress and state snapshot for a calibration job. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 278 | class HandEyeCalibStatus { | Statement / continuation | Contributes class HandEyeCalibStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | HandEyeCalibStatus() = default; | Statement / continuation | Contributes HandEyeCalibStatus() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 | /** @brief Loads status fields from a service response. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 283 | void FromJson(const nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(const nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | if (json.contains("status")) status_ = json["status"]; | Statement / continuation | Contributes if (json.contains("status")) status_ = json["status"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | if (json.contains("job_id") && !json["job_id"].is_null()) job_id_ = json["job_id"]; | Statement / continuation | Contributes if (json.contains("job_id") && !json["job_id"].is_null()) job_id_ = json["job_id"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | if (json.contains("stage") && !json["stage"].is_null()) stage_ = json["stage"]; | Statement / continuation | Contributes if (json.contains("stage") && !json["stage"].is_null()) stage_ = json["stage"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | if (json.contains("started_at") && !json["started_at"].is_null()) started_at_ = json["started_at"]; | Statement / continuation | Contributes if (json.contains("started_at") && !json["started_at"].is_null()) started_at_ = json["started_at"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | if (json.contains("finished_at") && !json["finished_at"].is_null()) finished_at_ = json["finished_at"]; | Statement / continuation | Contributes if (json.contains("finished_at") && !json["finished_at"].is_null()) finished_at_ = json["finished_at"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | if (json.contains("progress") && !json["progress"].is_null()) progress_ = json["progress"].get&lt;double&gt;(); | Statement / continuation | Contributes if (json.contains("progress") && !json["progress"].is_null()) progress_ = json["progress"].get&lt;double&gt;(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | if (json.contains("stage2_done") && !json["stage2_done"].is_null()) stage2_done_ = json["stage2_done"].get&lt;int&gt;(); | Statement / continuation | Contributes if (json.contains("stage2_done") && !json["stage2_done"].is_null()) stage2_done_ = json["stage2_done"].get&lt;int&gt;(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | if (json.contains("stage2_total") && !json["stage2_total"].is_null()) stage2_total_ = json["stage2_total"].get&lt;int&gt;(); | Statement / continuation | Contributes if (json.contains("stage2_total") && !json["stage2_total"].is_null()) stage2_total_ = json["stage2_total"].get&lt;int&gt;(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | if (json.contains("stage3_done") && !json["stage3_done"].is_null()) stage3_done_ = json["stage3_done"].get&lt;int&gt;(); | Statement / continuation | Contributes if (json.contains("stage3_done") && !json["stage3_done"].is_null()) stage3_done_ = json["stage3_done"].get&lt;int&gt;(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | if (json.contains("stage3_total") && !json["stage3_total"].is_null()) stage3_total_ = json["stage3_total"].get&lt;int&gt;(); | Statement / continuation | Contributes if (json.contains("stage3_total") && !json["stage3_total"].is_null()) stage3_total_ = json["stage3_total"].get&lt;int&gt;(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | if (json.contains("error") && !json["error"].is_null()) error_json_ = json["error"].dump(); | Statement / continuation | Contributes if (json.contains("error") && !json["error"].is_null()) error_json_ = json["error"].dump(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 296 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 297 | /** @brief Serializes status fields to JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 298 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | json["status"] = status_; | Statement / continuation | Contributes json["status"] = status_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | json["job_id"] = job_id_; | Statement / continuation | Contributes json["job_id"] = job_id_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | json["stage"] = stage_; | Statement / continuation | Contributes json["stage"] = stage_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | json["started_at"] = started_at_; | Statement / continuation | Contributes json["started_at"] = started_at_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | json["finished_at"] = finished_at_; | Statement / continuation | Contributes json["finished_at"] = finished_at_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | json["progress"] = progress_; | Statement / continuation | Contributes json["progress"] = progress_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 | json["stage2_done"] = stage2_done_; | Statement / continuation | Contributes json["stage2_done"] = stage2_done_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 | json["stage2_total"] = stage2_total_; | Statement / continuation | Contributes json["stage2_total"] = stage2_total_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | json["stage3_done"] = stage3_done_; | Statement / continuation | Contributes json["stage3_done"] = stage3_done_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | json["stage3_total"] = stage3_total_; | Statement / continuation | Contributes json["stage3_total"] = stage3_total_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | if (!error_json_.empty()) json["error"] = nlohmann::json::parse(error_json_); | Statement / continuation | Contributes if (!error_json_.empty()) json["error"] = nlohmann::json::parse(error_json_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 311 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 315 | std::string status_; | Configuration field | Sets std to :string status_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | std::string job_id_; | Configuration field | Sets std to :string job_id_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | std::string stage_; | Configuration field | Sets std to :string stage_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | std::string started_at_; | Configuration field | Sets std to :string started_at_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | std::string finished_at_; | Configuration field | Sets std to :string finished_at_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | double progress_ = 0.0; | Statement / continuation | Contributes double progress_ = 0.0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | int stage2_done_ = 0; | Statement / continuation | Contributes int stage2_done_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 | int stage2_total_ = 0; | Statement / continuation | Contributes int stage2_total_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 323 | int stage3_done_ = 0; | Statement / continuation | Contributes int stage3_done_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | int stage3_total_ = 0; | Statement / continuation | Contributes int stage3_total_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | std::string error_json_; | Configuration field | Sets std to :string error_json_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 327 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 328 | /** @brief Calibration result, quality metrics and optional error details. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 329 | class HandEyeCalibResult { | Statement / continuation | Contributes class HandEyeCalibResult { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | HandEyeCalibResult() = default; | Statement / continuation | Contributes HandEyeCalibResult() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 | /** @brief Loads a result response from JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 334 | void FromJson(const nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(const nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | if (json.contains("status")) status_ = json["status"]; | Statement / continuation | Contributes if (json.contains("status")) status_ = json["status"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | if (json.contains("job_id") && !json["job_id"].is_null()) job_id_ = json["job_id"]; | Statement / continuation | Contributes if (json.contains("job_id") && !json["job_id"].is_null()) job_id_ = json["job_id"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 337 | if (json.contains("summary") && !json["summary"].is_null()) summary_ = json["summary"]; | Statement / continuation | Contributes if (json.contains("summary") && !json["summary"].is_null()) summary_ = json["summary"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 338 | if (json.contains("result") && !json["result"].is_null()) result_json_ = json["result"].dump(); | Statement / continuation | Contributes if (json.contains("result") && !json["result"].is_null()) result_json_ = json["result"].dump(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | if (json.contains("result") && json["result"].is_object() | Statement / continuation | Contributes if (json.contains("result") && json["result"].is_object() to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 | && json["result"].contains("rms_px") && !json["result"]["rms_px"].is_null()) { | Statement / continuation | Contributes && json["result"].contains("rms_px") && !json["result"]["rms_px"].is_null()) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | reprojection_error_px_ = json["result"]["rms_px"].get&lt;double&gt;(); | Configuration field | Sets reprojection_error_px_ to json["result"]["rms_px"].get&lt;double&gt;();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 343 | if (json.contains("reprojection_error_px") && !json["reprojection_error_px"].is_null()) { | Statement / continuation | Contributes if (json.contains("reprojection_error_px") && !json["reprojection_error_px"].is_null()) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 | reprojection_error_px_ = json["reprojection_error_px"].get&lt;double&gt;(); | Configuration field | Sets reprojection_error_px_ to json["reprojection_error_px"].get&lt;double&gt;();. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 346 | if (json.contains("progress") && !json["progress"].is_null()) progress_ = json["progress"].get&lt;double&gt;(); | Statement / continuation | Contributes if (json.contains("progress") && !json["progress"].is_null()) progress_ = json["progress"].get&lt;double&gt;(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | if (json.contains("stage2_done") && !json["stage2_done"].is_null()) stage2_done_ = json["stage2_done"].get&lt;int&gt;(); | Statement / continuation | Contributes if (json.contains("stage2_done") && !json["stage2_done"].is_null()) stage2_done_ = json["stage2_done"].get&lt;int&gt;(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 | if (json.contains("stage2_total") && !json["stage2_total"].is_null()) stage2_total_ = json["stage2_total"].get&lt;int&gt;(); | Statement / continuation | Contributes if (json.contains("stage2_total") && !json["stage2_total"].is_null()) stage2_total_ = json["stage2_total"].get&lt;int&gt;(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 349 | if (json.contains("stage3_done") && !json["stage3_done"].is_null()) stage3_done_ = json["stage3_done"].get&lt;int&gt;(); | Statement / continuation | Contributes if (json.contains("stage3_done") && !json["stage3_done"].is_null()) stage3_done_ = json["stage3_done"].get&lt;int&gt;(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | if (json.contains("stage3_total") && !json["stage3_total"].is_null()) stage3_total_ = json["stage3_total"].get&lt;int&gt;(); | Statement / continuation | Contributes if (json.contains("stage3_total") && !json["stage3_total"].is_null()) stage3_total_ = json["stage3_total"].get&lt;int&gt;(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 351 | if (json.contains("error") && !json["error"].is_null()) error_json_ = json["error"].dump(); | Statement / continuation | Contributes if (json.contains("error") && !json["error"].is_null()) error_json_ = json["error"].dump(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 352 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 | /** @brief Serializes the result to JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 355 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | json["status"] = status_; | Statement / continuation | Contributes json["status"] = status_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 358 | json["job_id"] = job_id_; | Statement / continuation | Contributes json["job_id"] = job_id_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 359 | json["summary"] = summary_; | Statement / continuation | Contributes json["summary"] = summary_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 360 | json["reprojection_error_px"] = reprojection_error_px_; | Statement / continuation | Contributes json["reprojection_error_px"] = reprojection_error_px_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 | json["progress"] = progress_; | Statement / continuation | Contributes json["progress"] = progress_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 362 | json["stage2_done"] = stage2_done_; | Statement / continuation | Contributes json["stage2_done"] = stage2_done_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 363 | json["stage2_total"] = stage2_total_; | Statement / continuation | Contributes json["stage2_total"] = stage2_total_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | json["stage3_done"] = stage3_done_; | Statement / continuation | Contributes json["stage3_done"] = stage3_done_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 365 | json["stage3_total"] = stage3_total_; | Statement / continuation | Contributes json["stage3_total"] = stage3_total_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 366 | if (!result_json_.empty()) json["result"] = nlohmann::json::parse(result_json_); | Statement / continuation | Contributes if (!result_json_.empty()) json["result"] = nlohmann::json::parse(result_json_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | if (!error_json_.empty()) json["error"] = nlohmann::json::parse(error_json_); | Statement / continuation | Contributes if (!error_json_.empty()) json["error"] = nlohmann::json::parse(error_json_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 368 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 369 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 370 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 371 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | std::string status_; | Configuration field | Sets std to :string status_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 373 | std::string job_id_; | Configuration field | Sets std to :string job_id_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | std::string summary_; | Configuration field | Sets std to :string summary_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | std::string result_json_; | Configuration field | Sets std to :string result_json_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | double reprojection_error_px_ = 0.0; | Statement / continuation | Contributes double reprojection_error_px_ = 0.0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 377 | double progress_ = 0.0; | Statement / continuation | Contributes double progress_ = 0.0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 378 | int stage2_done_ = 0; | Statement / continuation | Contributes int stage2_done_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 379 | int stage2_total_ = 0; | Statement / continuation | Contributes int stage2_total_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 380 | int stage3_done_ = 0; | Statement / continuation | Contributes int stage3_done_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 381 | int stage3_total_ = 0; | Statement / continuation | Contributes int stage3_total_ = 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 382 | std::string error_json_; | Configuration field | Sets std to :string error_json_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 384 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 385 | /** @brief Result of applying calibrated camera extrinsics. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 386 | class HandEyeCalibApplyResult { | Statement / continuation | Contributes class HandEyeCalibApplyResult { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 387 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | HandEyeCalibApplyResult() = default; | Statement / continuation | Contributes HandEyeCalibApplyResult() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 389 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 390 | /** @brief Loads apply status from JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 391 | void FromJson(const nlohmann::json &json) { | Statement / continuation | Contributes void FromJson(const nlohmann::json &json) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 392 | if (json.contains("status")) status_ = json["status"]; | Statement / continuation | Contributes if (json.contains("status")) status_ = json["status"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 393 | if (json.contains("applied_path") && !json["applied_path"].is_null()) applied_path_ = json["applied_path"]; | Statement / continuation | Contributes if (json.contains("applied_path") && !json["applied_path"].is_null()) applied_path_ = json["applied_path"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 394 | if (json.contains("error") && !json["error"].is_null()) error_json_ = json["error"].dump(); | Statement / continuation | Contributes if (json.contains("error") && !json["error"].is_null()) error_json_ = json["error"].dump(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 395 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 396 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 397 | /** @brief Serializes apply status to JSON. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 398 | nlohmann::json ToJson() const { | Configuration field | Sets nlohmann to :json ToJson() const {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | nlohmann::json json; | Configuration field | Sets nlohmann to :json json;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 400 | json["status"] = status_; | Statement / continuation | Contributes json["status"] = status_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 | json["applied_path"] = applied_path_; | Statement / continuation | Contributes json["applied_path"] = applied_path_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 402 | if (!error_json_.empty()) json["error"] = nlohmann::json::parse(error_json_); | Statement / continuation | Contributes if (!error_json_.empty()) json["error"] = nlohmann::json::parse(error_json_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 403 | return json; | Statement / continuation | Contributes return json; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 404 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 405 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 406 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 407 | std::string status_; | Configuration field | Sets std to :string status_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | std::string applied_path_; | Configuration field | Sets std to :string applied_path_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 409 | std::string error_json_; | Configuration field | Sets std to :string error_json_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 411 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 412 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 413 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 414 | } // namespace booster::robot::vision | Statement / continuation | Contributes } // namespace booster::robot::vision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 415 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 416 | ---------------- handeye_calib_client.hpp ---------------- | Statement / continuation | Contributes ---------------- handeye_calib_client.hpp ---------------- to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 417 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 418 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 419 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 420 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 421 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 422 | #include &lt;booster/robot/rpc/rpc_client.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/rpc/rpc_client.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 423 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 424 | #include "handeye_calib_api.hpp" | Preprocessor directive | Applies #include "handeye_calib_api.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 425 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 426 | namespace booster { | Statement / continuation | Contributes namespace booster { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 427 | namespace robot { | Statement / continuation | Contributes namespace robot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 428 | namespace vision { | Statement / continuation | Contributes namespace vision { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 429 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 430 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 431 | * @brief Client for the optional auto hand-eye calibration service. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 432 | * @note Supported model: K1 \| T1 \| T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 433 | * @note Requires a compatible camera. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 434 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 435 | class HandEyeCalibClient { | Statement / continuation | Contributes class HandEyeCalibClient { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 436 | public: | Configuration field | Sets public to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 437 | HandEyeCalibClient() = default; | Statement / continuation | Contributes HandEyeCalibClient() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 438 | ~HandEyeCalibClient() = default; | Statement / continuation | Contributes ~HandEyeCalibClient() = default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 439 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 440 | /** @brief Connects to the default calibration service. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 441 | void Init(); | Statement / continuation | Contributes void Init(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 442 | /** @brief Connects to a named robot's calibration service. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 443 | void Init(const std::string &robot_name); | Statement / continuation | Contributes void Init(const std::string &robot_name); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 444 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 445 | /** @brief Sends a calibration request without parsing a response body. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 446 | int32_t SendApiRequest(HandEyeCalibApiId api_id, const std::string &param); | Statement / continuation | Contributes int32_t SendApiRequest(HandEyeCalibApiId api_id, const std::string &param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 447 | /** @brief Sends a calibration request and stores the raw response. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 448 | int32_t SendApiRequestWithResponse( | Statement / continuation | Contributes int32_t SendApiRequestWithResponse( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 449 | HandEyeCalibApiId api_id, | Statement / continuation | Contributes HandEyeCalibApiId api_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 450 | const std::string &param, | Statement / continuation | Contributes const std::string &param, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 451 | Response &resp); | Statement / continuation | Contributes Response &resp); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 452 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 453 | /** @brief Starts a calibration job. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 454 | int32_t StartCalibration(const StartHandEyeCalibParameter &param); | Statement / continuation | Contributes int32_t StartCalibration(const StartHandEyeCalibParameter &param); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 455 | /** @brief Stops the active calibration job. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 456 | int32_t StopCalibration(); | Statement / continuation | Contributes int32_t StopCalibration(); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 457 | /** @brief Gets the active job status. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 458 | int32_t GetStatus(HandEyeCalibStatus &status); | Statement / continuation | Contributes int32_t GetStatus(HandEyeCalibStatus &status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 459 | /** @brief Gets the most recent calibration result. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 460 | int32_t GetResult(HandEyeCalibResult &result); | Statement / continuation | Contributes int32_t GetResult(HandEyeCalibResult &result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 461 | /** @brief Applies the most recent result to camera extrinsics. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 462 | int32_t ApplyResult(HandEyeCalibApplyResult &result); | Statement / continuation | Contributes int32_t ApplyResult(HandEyeCalibApplyResult &result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 463 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 464 | private: | Configuration field | Sets private to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 465 | std::shared_ptr&lt;RpcClient&gt; rpc_client_; | Configuration field | Sets std to :shared_ptr&lt;RpcClient&gt; rpc_client_;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 466 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 467 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 468 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 469 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 470 | } // namespace booster::robot::vision | Statement / continuation | Contributes } // namespace booster::robot::vision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |


### Source group include

<a id="f-b33b4e80207cff"></a>

#### 10.766 Booster_T2/include/booster_t2/action_sequence.hpp

- Package and format — · cpp · mode depends on caller. 82 lines.
- Role action sequence — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/extended_action_capability.hpp](part_075.md#f-f21c40e66d9bef).
- Referenced by [Booster_T2/include/booster_t2/action_sequence_backend.hpp](#f-b5b493a471a97c), [Booster_T2/include/booster_t2/action_sequence_executor.hpp](#f-1572ee944bd55d), [Booster_T2/include/booster_t2/action_sequence_formatter.hpp](#f-f2beaad711a6ad), [Booster_T2/include/booster_t2/action_sequence_store.hpp](#f-b288f1de144eb0), [Booster_T2/src/core/action_sequence.cpp](part_077.md#f-dba08e2c2ccf01).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  #include <vector>
    6  
    7  #include "booster_t2/extended_action_capability.hpp"
    8  
    9  namespace booster_t2 {
   10  
   11  enum class ActionSequenceStatus
   12  {
   13      IDLE = 0,
   14      READY,
   15      RUNNING,
   16      COMPLETED,
   17  
   18      BLOCKED_VALIDATION,
   19      FAILED_EXECUTION,
   20      FAILED_TIMEOUT,
   21      FAILED_SEQUENCE
   22  };
   23  
   24  struct ActionSequenceStep
   25  {
   26      std::string name;
   27  
   28      ExtendedAction action =
   29          ExtendedAction::WAVE_HAND;
   30  
   31      std::uint32_t timeout_ms = 5000;
   32  
   33      bool requires_artifact = false;
   34      bool requires_trajectory_id = false;
   35      bool requires_configuration = false;
   36  };
   37  
   38  struct ActionSequenceDefinition
   39  {
   40      std::string name;
   41  
   42      std::vector<ActionSequenceStep> steps;
   43  };
   44  
   45  struct ActionSequenceStepResult
   46  {
   47      std::size_t index = 0;
   48  
   49      std::string name;
   50  
   51      ExtendedAction action =
   52          ExtendedAction::WAVE_HAND;
   53  
   54      bool validation_passed = false;
   55      bool execution_attempted = false;
   56      bool execution_succeeded = false;
   57  
   58      std::string reason;
   59  };
   60  
   61  struct ActionSequenceResult
   62  {
   63      ActionSequenceStatus status =
   64          ActionSequenceStatus::IDLE;
   65  
   66      std::string sequence_name;
   67  
   68      std::size_t completed_steps = 0;
   69  
   70      std::vector<ActionSequenceStepResult>
   71          steps;
   72  
   73      std::string reason;
   74  };
   75  
   76  const char* actionSequenceStatusToString(
   77      ActionSequenceStatus status);
   78  
   79  ActionSequenceDefinition
   80  makeDemoActionSequence();
   81  
   82  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include "booster_t2/extended_action_capability.hpp" | Preprocessor directive | Applies #include "booster_t2/extended_action_capability.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | enum class ActionSequenceStatus | Type, namespace or function declaration | Introduces enum class ActionSequenceStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | IDLE = 0, | Assignment / declaration | Sets or initializes state with IDLE = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | READY, | Statement / continuation | Contributes READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | RUNNING, | Statement / continuation | Contributes RUNNING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | COMPLETED, | Statement / continuation | Contributes COMPLETED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | BLOCKED_VALIDATION, | Statement / continuation | Contributes BLOCKED_VALIDATION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | FAILED_EXECUTION, | Statement / continuation | Contributes FAILED_EXECUTION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | FAILED_TIMEOUT, | Statement / continuation | Contributes FAILED_TIMEOUT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | FAILED_SEQUENCE | Statement / continuation | Contributes FAILED_SEQUENCE to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | struct ActionSequenceStep | Type, namespace or function declaration | Introduces struct ActionSequenceStep. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | std::string name; | Statement / continuation | Contributes std::string name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | ExtendedAction action = | Statement / continuation | Contributes ExtendedAction action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | ExtendedAction::WAVE_HAND; | Statement / continuation | Contributes ExtendedAction::WAVE_HAND; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | std::uint32_t timeout_ms = 5000; | Assignment / declaration | Sets or initializes state with std::uint32_t timeout_ms = 5000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | bool requires_artifact = false; | Assignment / declaration | Sets or initializes state with bool requires_artifact = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | bool requires_trajectory_id = false; | Assignment / declaration | Sets or initializes state with bool requires_trajectory_id = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | bool requires_configuration = false; | Assignment / declaration | Sets or initializes state with bool requires_configuration = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | struct ActionSequenceDefinition | Type, namespace or function declaration | Introduces struct ActionSequenceDefinition. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 39 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | std::string name; | Statement / continuation | Contributes std::string name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | std::vector&lt;ActionSequenceStep&gt; steps; | Statement / continuation | Contributes std::vector&lt;ActionSequenceStep&gt; steps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | struct ActionSequenceStepResult | Type, namespace or function declaration | Introduces struct ActionSequenceStepResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | std::size_t index = 0; | Assignment / declaration | Sets or initializes state with std::size_t index = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | std::string name; | Statement / continuation | Contributes std::string name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | ExtendedAction action = | Statement / continuation | Contributes ExtendedAction action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | ExtendedAction::WAVE_HAND; | Statement / continuation | Contributes ExtendedAction::WAVE_HAND; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | bool validation_passed = false; | Assignment / declaration | Sets or initializes state with bool validation_passed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | bool execution_attempted = false; | Assignment / declaration | Sets or initializes state with bool execution_attempted = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | bool execution_succeeded = false; | Assignment / declaration | Sets or initializes state with bool execution_succeeded = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | struct ActionSequenceResult | Type, namespace or function declaration | Introduces struct ActionSequenceResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 62 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | ActionSequenceStatus status = | Statement / continuation | Contributes ActionSequenceStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | ActionSequenceStatus::IDLE; | Statement / continuation | Contributes ActionSequenceStatus::IDLE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | std::string sequence_name; | Statement / continuation | Contributes std::string sequence_name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | std::size_t completed_steps = 0; | Assignment / declaration | Sets or initializes state with std::size_t completed_steps = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | std::vector&lt;ActionSequenceStepResult&gt; | Statement / continuation | Contributes std::vector&lt;ActionSequenceStepResult&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | steps; | Statement / continuation | Contributes steps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | const char* actionSequenceStatusToString( | Call, signature or argument list | Uses actionSequenceStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | actionSequenceStatusToString |
| 77 | ActionSequenceStatus status); | Statement / continuation | Contributes ActionSequenceStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | ActionSequenceDefinition | Statement / continuation | Contributes ActionSequenceDefinition to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | makeDemoActionSequence(); | Call, signature or argument list | Uses makeDemoActionSequence in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | makeDemoActionSequence |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b5b493a471a97c"></a>

#### 10.767 Booster_T2/include/booster_t2/action_sequence_backend.hpp

- Package and format — · cpp · mode depends on caller. 28 lines.
- Role action sequence backend — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/action_sequence.hpp](#f-b33b4e80207cff).
- Referenced by [Booster_T2/include/booster_t2/action_sequence_executor.hpp](#f-1572ee944bd55d), [Booster_T2/include/booster_t2/mock_action_sequence_backend.hpp](part_075.md#f-5a974703225b92).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/action_sequence.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  struct ActionExecutionResult
   10  {
   11      bool success = false;
   12      bool timed_out = false;
   13  
   14      int rpc_code = 0;
   15  
   16      std::string reason;
   17  };
   18  
   19  class ActionSequenceBackend
   20  {
   21  public:
   22      virtual ~ActionSequenceBackend() = default;
   23  
   24      virtual ActionExecutionResult execute(
   25          const ActionSequenceStep& step) = 0;
   26  };
   27  
   28  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/action_sequence.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | struct ActionExecutionResult | Type, namespace or function declaration | Introduces struct ActionExecutionResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | bool success = false; | Assignment / declaration | Sets or initializes state with bool success = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | bool timed_out = false; | Assignment / declaration | Sets or initializes state with bool timed_out = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | int rpc_code = 0; | Assignment / declaration | Sets or initializes state with int rpc_code = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | class ActionSequenceBackend | Type, namespace or function declaration | Introduces class ActionSequenceBackend. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | virtual ~ActionSequenceBackend() = default; | Assignment / declaration | Sets or initializes state with virtual ~ActionSequenceBackend() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | virtual ActionExecutionResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 25 | const ActionSequenceStep& step) = 0; | Assignment / declaration | Sets or initializes state with const ActionSequenceStep& step) = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1572ee944bd55d"></a>

#### 10.768 Booster_T2/include/booster_t2/action_sequence_executor.hpp

- Package and format — · cpp · mode depends on caller. 18 lines.
- Role action sequence executor — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/action_sequence.hpp](#f-b33b4e80207cff), [Booster_T2/include/booster_t2/action_sequence_backend.hpp](#f-b5b493a471a97c), [Booster_T2/include/booster_t2/action_validation.hpp](#f-722ed5f88799e0).
- Referenced by [Booster_T2/src/core/action_sequence_executor.cpp](part_077.md#f-f87526a8b7077c), [Booster_T2/tests/test_action_sequence.cpp](part_082.md#f-01de8db94422e0), [Booster_T2/tools/booster_action_sequence.cpp](part_085.md#f-98ede6c17422d9).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/action_sequence.hpp"
    4  #include "booster_t2/action_sequence_backend.hpp"
    5  #include "booster_t2/action_validation.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class ActionSequenceExecutor
   10  {
   11  public:
   12      ActionSequenceResult execute(
   13          const ActionSequenceDefinition& sequence,
   14          const ActionValidationRequest& base_request,
   15          ActionSequenceBackend& backend) const;
   16  };
   17  
   18  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/action_sequence.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/action_sequence_backend.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence_backend.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/action_validation.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class ActionSequenceExecutor | Type, namespace or function declaration | Introduces class ActionSequenceExecutor. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ActionSequenceResult execute( | Call, signature or argument list | Uses execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | execute |
| 13 | const ActionSequenceDefinition& sequence, | Statement / continuation | Contributes const ActionSequenceDefinition& sequence, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | const ActionValidationRequest& base_request, | Statement / continuation | Contributes const ActionValidationRequest& base_request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | ActionSequenceBackend& backend) const; | Statement / continuation | Contributes ActionSequenceBackend& backend) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f2beaad711a6ad"></a>

#### 10.769 Booster_T2/include/booster_t2/action_sequence_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role action sequence formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/action_sequence.hpp](#f-b33b4e80207cff).
- Referenced by [Booster_T2/src/core/action_sequence_formatter.cpp](part_077.md#f-94c3c80928e57d), [Booster_T2/tests/test_action_sequence.cpp](part_082.md#f-01de8db94422e0), [Booster_T2/tools/booster_action_sequence.cpp](part_085.md#f-98ede6c17422d9).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/action_sequence.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class ActionSequenceFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const ActionSequenceResult& result) const;
   14  
   15      std::string toJson(
   16          const ActionSequenceResult& result) const;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/action_sequence.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class ActionSequenceFormatter | Type, namespace or function declaration | Introduces class ActionSequenceFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const ActionSequenceResult& result) const; | Statement / continuation | Contributes const ActionSequenceResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const ActionSequenceResult& result) const; | Statement / continuation | Contributes const ActionSequenceResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b288f1de144eb0"></a>

#### 10.770 Booster_T2/include/booster_t2/action_sequence_store.hpp

- Package and format — · cpp · mode depends on caller. 23 lines.
- Role action sequence store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/action_sequence.hpp](#f-b33b4e80207cff).
- Referenced by [Booster_T2/src/core/action_sequence_store.cpp](part_077.md#f-26474997cca06d), [Booster_T2/tests/test_action_sequence.cpp](part_082.md#f-01de8db94422e0).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/action_sequence.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class ActionSequenceStore
   10  {
   11  public:
   12      void update(
   13          const ActionSequenceResult& result);
   14  
   15      ActionSequenceResult snapshot() const;
   16  
   17  private:
   18      mutable std::mutex mutex_;
   19  
   20      ActionSequenceResult result_;
   21  };
   22  
   23  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/action_sequence.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class ActionSequenceStore | Type, namespace or function declaration | Introduces class ActionSequenceStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const ActionSequenceResult& result); | Statement / continuation | Contributes const ActionSequenceResult& result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | ActionSequenceResult snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | ActionSequenceResult result_; | Statement / continuation | Contributes ActionSequenceResult result_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-722ed5f88799e0"></a>

#### 10.771 Booster_T2/include/booster_t2/action_validation.hpp

- Package and format — · cpp · mode depends on caller. 71 lines.
- Role action validation — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/extended_action_capability.hpp](part_075.md#f-f21c40e66d9bef).
- Referenced by [Booster_T2/include/booster_t2/action_sequence_executor.hpp](#f-1572ee944bd55d), [Booster_T2/include/booster_t2/action_validation_formatter.hpp](#f-f92280cbe3eee7), [Booster_T2/include/booster_t2/action_validation_service.hpp](#f-c82f54df7664e7), [Booster_T2/include/booster_t2/action_validation_store.hpp](#f-b570e5d4696f58), [Booster_T2/include/booster_t2/action_validator.hpp](#f-8e00678f4e6de9), [Booster_T2/include/booster_t2/trained_trajectory_service.hpp](part_076.md#f-f32a8154722a2a), [Booster_T2/src/core/action_validation.cpp](part_077.md#f-24828fa5682a02).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/extended_action_capability.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  enum class ActionValidationStatus
   10  {
   11      UNKNOWN = 0,
   12  
   13      AUTHORIZED,
   14  
   15      BLOCKED_UNSUPPORTED_T2,
   16      BLOCKED_POLICY,
   17      BLOCKED_ALREADY_COVERED,
   18  
   19      BLOCKED_COMMANDS_DISABLED,
   20      BLOCKED_EXECUTE_NOT_CONFIRMED,
   21  
   22      BLOCKED_SERVICE_UNAVAILABLE,
   23      BLOCKED_MODE_UNKNOWN,
   24      BLOCKED_MODE_UNACCEPTABLE,
   25  
   26      BLOCKED_MISSING_ARTIFACT,
   27      BLOCKED_MISSING_TID,
   28      BLOCKED_CONFIGURATION_UNVERIFIED
   29  };
   30  
   31  struct ActionValidationRequest
   32  {
   33      ExtendedAction action =
   34          ExtendedAction::WAVE_HAND;
   35  
   36      bool hardware_enabled = false;
   37      bool commands_enabled = false;
   38      bool explicit_execute = false;
   39  
   40      bool service_available = false;
   41  
   42      bool mode_known = false;
   43      bool mode_acceptable = false;
   44  
   45      bool artifact_available = false;
   46      bool trajectory_id_available = false;
   47  
   48      bool configuration_verified = false;
   49  };
   50  
   51  struct ActionValidationResult
   52  {
   53      ExtendedAction action =
   54          ExtendedAction::WAVE_HAND;
   55  
   56      ActionCapabilityState capability_state =
   57          ActionCapabilityState::NOT_T2_SUPPORTED;
   58  
   59      ActionValidationStatus status =
   60          ActionValidationStatus::UNKNOWN;
   61  
   62      bool authorized = false;
   63  
   64      std::string sdk_method;
   65      std::string reason;
   66  };
   67  
   68  const char* actionValidationStatusToString(
   69      ActionValidationStatus status);
   70  
   71  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/extended_action_capability.hpp" | Preprocessor directive | Applies #include "booster_t2/extended_action_capability.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | enum class ActionValidationStatus | Type, namespace or function declaration | Introduces enum class ActionValidationStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | AUTHORIZED, | Statement / continuation | Contributes AUTHORIZED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | BLOCKED_UNSUPPORTED_T2, | Statement / continuation | Contributes BLOCKED_UNSUPPORTED_T2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | BLOCKED_POLICY, | Statement / continuation | Contributes BLOCKED_POLICY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | BLOCKED_ALREADY_COVERED, | Statement / continuation | Contributes BLOCKED_ALREADY_COVERED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | BLOCKED_COMMANDS_DISABLED, | Statement / continuation | Contributes BLOCKED_COMMANDS_DISABLED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | BLOCKED_EXECUTE_NOT_CONFIRMED, | Statement / continuation | Contributes BLOCKED_EXECUTE_NOT_CONFIRMED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | BLOCKED_SERVICE_UNAVAILABLE, | Statement / continuation | Contributes BLOCKED_SERVICE_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | BLOCKED_MODE_UNKNOWN, | Statement / continuation | Contributes BLOCKED_MODE_UNKNOWN, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | BLOCKED_MODE_UNACCEPTABLE, | Statement / continuation | Contributes BLOCKED_MODE_UNACCEPTABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | BLOCKED_MISSING_ARTIFACT, | Statement / continuation | Contributes BLOCKED_MISSING_ARTIFACT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | BLOCKED_MISSING_TID, | Statement / continuation | Contributes BLOCKED_MISSING_TID, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | BLOCKED_CONFIGURATION_UNVERIFIED | Statement / continuation | Contributes BLOCKED_CONFIGURATION_UNVERIFIED to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | struct ActionValidationRequest | Type, namespace or function declaration | Introduces struct ActionValidationRequest. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | ExtendedAction action = | Statement / continuation | Contributes ExtendedAction action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | ExtendedAction::WAVE_HAND; | Statement / continuation | Contributes ExtendedAction::WAVE_HAND; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | bool hardware_enabled = false; | Assignment / declaration | Sets or initializes state with bool hardware_enabled = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | bool commands_enabled = false; | Assignment / declaration | Sets or initializes state with bool commands_enabled = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | bool explicit_execute = false; | Assignment / declaration | Sets or initializes state with bool explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | bool service_available = false; | Assignment / declaration | Sets or initializes state with bool service_available = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | bool mode_known = false; | Assignment / declaration | Sets or initializes state with bool mode_known = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | bool mode_acceptable = false; | Assignment / declaration | Sets or initializes state with bool mode_acceptable = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | bool artifact_available = false; | Assignment / declaration | Sets or initializes state with bool artifact_available = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | bool trajectory_id_available = false; | Assignment / declaration | Sets or initializes state with bool trajectory_id_available = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | bool configuration_verified = false; | Assignment / declaration | Sets or initializes state with bool configuration_verified = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | struct ActionValidationResult | Type, namespace or function declaration | Introduces struct ActionValidationResult. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 52 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | ExtendedAction action = | Statement / continuation | Contributes ExtendedAction action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | ExtendedAction::WAVE_HAND; | Statement / continuation | Contributes ExtendedAction::WAVE_HAND; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | ActionCapabilityState capability_state = | Statement / continuation | Contributes ActionCapabilityState capability_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | ActionCapabilityState::NOT_T2_SUPPORTED; | Statement / continuation | Contributes ActionCapabilityState::NOT_T2_SUPPORTED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | ActionValidationStatus status = | Statement / continuation | Contributes ActionValidationStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | ActionValidationStatus::UNKNOWN; | Statement / continuation | Contributes ActionValidationStatus::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | bool authorized = false; | Assignment / declaration | Sets or initializes state with bool authorized = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | std::string sdk_method; | Statement / continuation | Contributes std::string sdk_method; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | const char* actionValidationStatusToString( | Call, signature or argument list | Uses actionValidationStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | actionValidationStatusToString |
| 69 | ActionValidationStatus status); | Statement / continuation | Contributes ActionValidationStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f92280cbe3eee7"></a>

#### 10.772 Booster_T2/include/booster_t2/action_validation_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role action validation formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/action_validation.hpp](#f-722ed5f88799e0).
- Referenced by [Booster_T2/src/core/action_validation_formatter.cpp](part_077.md#f-158e77ae40bbda), [Booster_T2/tests/test_action_validation.cpp](part_082.md#f-f556eeb52246fe), [Booster_T2/tools/booster_action_validator.cpp](part_085.md#f-335185bc95ac0c), [Booster_T2/tools/booster_real_action_validation_probe.cpp](part_086.md#f-3f6cf9932ffd13).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/action_validation.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class ActionValidationFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const ActionValidationResult& result) const;
   14  
   15      std::string toJson(
   16          const ActionValidationResult& result) const;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/action_validation.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class ActionValidationFormatter | Type, namespace or function declaration | Introduces class ActionValidationFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const ActionValidationResult& result) const; | Statement / continuation | Contributes const ActionValidationResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const ActionValidationResult& result) const; | Statement / continuation | Contributes const ActionValidationResult& result) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c82f54df7664e7"></a>

#### 10.773 Booster_T2/include/booster_t2/action_validation_service.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role action validation service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/action_validation.hpp](#f-722ed5f88799e0).
- Referenced by [Booster_T2/src/core/action_sequence_executor.cpp](part_077.md#f-f87526a8b7077c), [Booster_T2/src/core/action_validation_service.cpp](part_077.md#f-80f9c9d1406401), [Booster_T2/src/core/trained_trajectory_service.cpp](part_081.md#f-f261731a0d9d13), [Booster_T2/tests/test_action_validation.cpp](part_082.md#f-f556eeb52246fe), [Booster_T2/tools/booster_action_validator.cpp](part_085.md#f-335185bc95ac0c), [Booster_T2/tools/booster_real_action_validation_probe.cpp](part_086.md#f-3f6cf9932ffd13).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/action_validation.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class ActionValidationService
    8  {
    9  public:
   10      ActionValidationResult evaluate(
   11          const ActionValidationRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/action_validation.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class ActionValidationService | Type, namespace or function declaration | Introduces class ActionValidationService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | ActionValidationResult evaluate( | Call, signature or argument list | Uses evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluate |
| 11 | const ActionValidationRequest& request) const; | Statement / continuation | Contributes const ActionValidationRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b570e5d4696f58"></a>

#### 10.774 Booster_T2/include/booster_t2/action_validation_store.hpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role action validation store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/action_validation.hpp](#f-722ed5f88799e0).
- Referenced by [Booster_T2/src/core/action_validation_store.cpp](part_077.md#f-770a69b168ecde), [Booster_T2/tests/test_action_validation.cpp](part_082.md#f-f556eeb52246fe).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/action_validation.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class ActionValidationStore
   10  {
   11  public:
   12      void update(
   13          const ActionValidationResult& result);
   14  
   15      ActionValidationResult snapshot() const;
   16  
   17  private:
   18      mutable std::mutex mutex_;
   19      ActionValidationResult result_;
   20  };
   21  
   22  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/action_validation.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class ActionValidationStore | Type, namespace or function declaration | Introduces class ActionValidationStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const ActionValidationResult& result); | Statement / continuation | Contributes const ActionValidationResult& result); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | ActionValidationResult snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | ActionValidationResult result_; | Statement / continuation | Contributes ActionValidationResult result_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-8e00678f4e6de9"></a>

#### 10.775 Booster_T2/include/booster_t2/action_validator.hpp

- Package and format — · cpp · mode depends on caller. 14 lines.
- Role action validator — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/action_validation.hpp](#f-722ed5f88799e0).
- Referenced by [Booster_T2/src/core/action_validation_service.cpp](part_077.md#f-80f9c9d1406401), [Booster_T2/src/core/action_validator.cpp](part_077.md#f-6a6f0c890ab2d8).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/action_validation.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class ActionValidator
    8  {
    9  public:
   10      ActionValidationResult validate(
   11          const ActionValidationRequest& request) const;
   12  };
   13  
   14  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/action_validation.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class ActionValidator | Type, namespace or function declaration | Introduces class ActionValidator. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | ActionValidationResult validate( | Call, signature or argument list | Uses validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validate |
| 11 | const ActionValidationRequest& request) const; | Statement / continuation | Contributes const ActionValidationRequest& request) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c5b00b3181e157"></a>

#### 10.776 Booster_T2/include/booster_t2/application.hpp

- Package and format — · cpp · mode depends on caller. 48 lines.
- Role application — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/command_interface.hpp](part_075.md#f-f01c51cf8e01af), [Booster_T2/include/booster_t2/profile.hpp](part_076.md#f-b47343b10b66b1), [Booster_T2/include/booster_t2/robot_interface.hpp](part_076.md#f-757a27c6213193).
- Referenced by [Booster_T2/src/core/application.cpp](part_077.md#f-dbf8449a6ae943), [Booster_T2/tests/test_application_factory.cpp](part_082.md#f-3fadc2db05a27d), [Booster_T2/tools/booster_app.cpp](part_085.md#f-bec2c6847b67cd).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <memory>
    4  #include <string>
    5  
    6  #include "booster_t2/command_interface.hpp"
    7  #include "booster_t2/profile.hpp"
    8  #include "booster_t2/robot_interface.hpp"
    9  
   10  namespace booster_t2 {
   11  
   12  enum class StartupStatus
   13  {
   14      READY = 0,
   15      HARDWARE_PENDING,
   16      COMMAND_PROFILE_BLOCKED,
   17      CONFIG_ERROR,
   18      INITIALIZATION_ERROR
   19  };
   20  
   21  const char* toString(
   22      StartupStatus status);
   23  
   24  struct ApplicationContext
   25  {
   26      StartupStatus status =
   27          StartupStatus::CONFIG_ERROR;
   28  
   29      StartupProfile profile =
   30          StartupProfile::UNKNOWN;
   31  
   32      ProfileConfig config;
   33  
   34      std::unique_ptr<RobotInterface> robot;
   35  
   36      CommandInterface* command = nullptr;
   37  
   38      std::string message;
   39  };
   40  
   41  class ApplicationFactory
   42  {
   43  public:
   44      ApplicationContext create(
   45          const ProfileConfig& config) const;
   46  };
   47  
   48  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include "booster_t2/command_interface.hpp" | Preprocessor directive | Applies #include "booster_t2/command_interface.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/profile.hpp" | Preprocessor directive | Applies #include "booster_t2/profile.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/robot_interface.hpp" | Preprocessor directive | Applies #include "booster_t2/robot_interface.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | enum class StartupStatus | Type, namespace or function declaration | Introduces enum class StartupStatus. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | READY = 0, | Assignment / declaration | Sets or initializes state with READY = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | HARDWARE_PENDING, | Statement / continuation | Contributes HARDWARE_PENDING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | COMMAND_PROFILE_BLOCKED, | Statement / continuation | Contributes COMMAND_PROFILE_BLOCKED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | CONFIG_ERROR, | Statement / continuation | Contributes CONFIG_ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | INITIALIZATION_ERROR | Statement / continuation | Contributes INITIALIZATION_ERROR to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | const char* toString( | Call, signature or argument list | Uses toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toString |
| 22 | StartupStatus status); | Statement / continuation | Contributes StartupStatus status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | struct ApplicationContext | Type, namespace or function declaration | Introduces struct ApplicationContext. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | StartupStatus status = | Statement / continuation | Contributes StartupStatus status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | StartupStatus::CONFIG_ERROR; | Statement / continuation | Contributes StartupStatus::CONFIG_ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | StartupProfile profile = | Statement / continuation | Contributes StartupProfile profile = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | StartupProfile::UNKNOWN; | Statement / continuation | Contributes StartupProfile::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | ProfileConfig config; | Statement / continuation | Contributes ProfileConfig config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | std::unique_ptr&lt;RobotInterface&gt; robot; | Statement / continuation | Contributes std::unique_ptr&lt;RobotInterface&gt; robot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | CommandInterface* command = nullptr; | Assignment / declaration | Sets or initializes state with CommandInterface* command = nullptr;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | class ApplicationFactory | Type, namespace or function declaration | Introduces class ApplicationFactory. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | ApplicationContext create( | Call, signature or argument list | Uses create in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | create |
| 45 | const ProfileConfig& config) const; | Statement / continuation | Contributes const ProfileConfig& config) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-296e857018250d"></a>

#### 10.777 Booster_T2/include/booster_t2/application_state_formatter.hpp

- Package and format — · cpp · mode depends on caller. 30 lines.
- Role application state formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/application_state_machine.hpp](#f-e23360e979be6c).
- Referenced by [Booster_T2/src/core/application_state_formatter.cpp](part_077.md#f-6e2c307c748d59), [Booster_T2/tests/test_application_state_machine.cpp](part_082.md#f-e5063eeea990b9), [Booster_T2/tools/booster_state_machine.cpp](part_088.md#f-2df450308efe37).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/application_state_machine.hpp"
    6  
    7  
    8  namespace booster_t2
    9  {
   10  
   11  
   12  class ApplicationStateFormatter
   13  {
   14  
   15  public:
   16  
   17      static std::string FormatState(
   18          const ApplicationStateMachine& machine
   19      );
   20  
   21  
   22      static std::string FormatTransition(
   23          const ApplicationTransition& transition
   24      );
   25  
   26  
   27  };
   28  
   29  
   30  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/application_state_machine.hpp" | Preprocessor directive | Applies #include "booster_t2/application_state_machine.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | class ApplicationStateFormatter | Type, namespace or function declaration | Introduces class ApplicationStateFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | static std::string FormatState( | Call, signature or argument list | Uses FormatState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatState |
| 18 | const ApplicationStateMachine& machine | Statement / continuation | Contributes const ApplicationStateMachine& machine to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | static std::string FormatTransition( | Call, signature or argument list | Uses FormatTransition in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatTransition |
| 23 | const ApplicationTransition& transition | Statement / continuation | Contributes const ApplicationTransition& transition to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-e23360e979be6c"></a>

#### 10.778 Booster_T2/include/booster_t2/application_state_machine.hpp

- Package and format — · cpp · mode depends on caller. 110 lines.
- Role application state machine — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/application_state_formatter.hpp](#f-296e857018250d), [Booster_T2/include/booster_t2/booster_t2_wrapper.hpp](part_075.md#f-3993faa9c5616f), [Booster_T2/src/core/application_state_machine.cpp](part_077.md#f-fb7346da24f20f), [Booster_T2/tests/test_application_state_machine.cpp](part_082.md#f-e5063eeea990b9), [Booster_T2/tools/booster_state_machine.cpp](part_088.md#f-2df450308efe37).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  #include <string>
    5  #include <vector>
    6  
    7  
    8  namespace booster_t2
    9  {
   10  
   11  
   12  enum class ApplicationState
   13  {
   14      STARTUP = 0,
   15      IDLE,
   16      READY,
   17      ACTIVE,
   18      PAUSED,
   19      ERROR,
   20      SHUTDOWN
   21  };
   22  
   23  
   24  struct ApplicationTransition
   25  {
   26      std::uint64_t sequence = 0;
   27  
   28      ApplicationState from =
   29          ApplicationState::STARTUP;
   30  
   31      ApplicationState to =
   32          ApplicationState::STARTUP;
   33  
   34      bool accepted = false;
   35  
   36      std::string reason;
   37  };
   38  
   39  
   40  class ApplicationStateMachine
   41  {
   42  
   43  public:
   44  
   45      ApplicationStateMachine();
   46  
   47  
   48      ApplicationState State() const;
   49  
   50  
   51      bool TransitionTo(
   52          ApplicationState target,
   53          const std::string& reason = ""
   54      );
   55  
   56  
   57      bool Reset();
   58  
   59  
   60      bool IsTerminal() const;
   61  
   62  
   63      const std::string&
   64      LastReason() const;
   65  
   66  
   67      const std::vector<ApplicationTransition>&
   68      History() const;
   69  
   70  
   71      static bool IsTransitionAllowed(
   72          ApplicationState from,
   73          ApplicationState to
   74      );
   75  
   76  
   77      static const char*
   78      StateName(
   79          ApplicationState state
   80      );
   81  
   82  
   83  private:
   84  
   85      void RecordTransition(
   86          ApplicationState from,
   87          ApplicationState to,
   88          bool accepted,
   89          const std::string& reason
   90      );
   91  
   92  
   93      ApplicationState state_ =
   94          ApplicationState::STARTUP;
   95  
   96  
   97      std::uint64_t transition_sequence_ =
   98          0;
   99  
  100  
  101      std::string last_reason_;
  102  
  103  
  104      std::vector<ApplicationTransition>
  105          history_;
  106  
  107  };
  108  
  109  
  110  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 | Type, namespace or function declaration | Introduces namespace booster_t2. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | enum class ApplicationState | Type, namespace or function declaration | Introduces enum class ApplicationState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | STARTUP = 0, | Assignment / declaration | Sets or initializes state with STARTUP = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | IDLE, | Statement / continuation | Contributes IDLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | READY, | Statement / continuation | Contributes READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | ACTIVE, | Statement / continuation | Contributes ACTIVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | PAUSED, | Statement / continuation | Contributes PAUSED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | ERROR, | Statement / continuation | Contributes ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | SHUTDOWN | Statement / continuation | Contributes SHUTDOWN to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | struct ApplicationTransition | Type, namespace or function declaration | Introduces struct ApplicationTransition. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | std::uint64_t sequence = 0; | Assignment / declaration | Sets or initializes state with std::uint64_t sequence = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | ApplicationState from = | Statement / continuation | Contributes ApplicationState from = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | ApplicationState::STARTUP; | Statement / continuation | Contributes ApplicationState::STARTUP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | ApplicationState to = | Statement / continuation | Contributes ApplicationState to = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | ApplicationState::STARTUP; | Statement / continuation | Contributes ApplicationState::STARTUP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | bool accepted = false; | Assignment / declaration | Sets or initializes state with bool accepted = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | class ApplicationStateMachine | Type, namespace or function declaration | Introduces class ApplicationStateMachine. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | ApplicationStateMachine(); | Call, signature or argument list | Uses ApplicationStateMachine in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateMachine |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | ApplicationState State() const; | Call, signature or argument list | Uses State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | State |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | bool TransitionTo( | Call, signature or argument list | Uses TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TransitionTo |
| 52 | ApplicationState target, | Statement / continuation | Contributes ApplicationState target, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | const std::string& reason = "" | Assignment / declaration | Sets or initializes state with const std::string& reason = "". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | bool Reset(); | Call, signature or argument list | Uses Reset in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Reset |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | bool IsTerminal() const; | Call, signature or argument list | Uses IsTerminal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | IsTerminal |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | const std::string& | Statement / continuation | Contributes const std::string& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | LastReason() const; | Call, signature or argument list | Uses LastReason in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LastReason |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | const std::vector&lt;ApplicationTransition&gt;& | Statement / continuation | Contributes const std::vector&lt;ApplicationTransition&gt;& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | History() const; | Call, signature or argument list | Uses History in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | History |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | static bool IsTransitionAllowed( | Call, signature or argument list | Uses IsTransitionAllowed in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | IsTransitionAllowed |
| 72 | ApplicationState from, | Statement / continuation | Contributes ApplicationState from, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | ApplicationState to | Statement / continuation | Contributes ApplicationState to to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | static const char* | Statement / continuation | Contributes static const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | StateName( | Call, signature or argument list | Uses StateName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StateName |
| 79 | ApplicationState state | Statement / continuation | Contributes ApplicationState state to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | void RecordTransition( | Call, signature or argument list | Uses RecordTransition in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RecordTransition |
| 86 | ApplicationState from, | Statement / continuation | Contributes ApplicationState from, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | ApplicationState to, | Statement / continuation | Contributes ApplicationState to, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | bool accepted, | Statement / continuation | Contributes bool accepted, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | const std::string& reason | Statement / continuation | Contributes const std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | ApplicationState state_ = | Statement / continuation | Contributes ApplicationState state_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | ApplicationState::STARTUP; | Statement / continuation | Contributes ApplicationState::STARTUP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | std::uint64_t transition_sequence_ = | Statement / continuation | Contributes std::uint64_t transition_sequence_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | 0; | Statement / continuation | Contributes 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | std::string last_reason_; | Statement / continuation | Contributes std::string last_reason_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | std::vector&lt;ApplicationTransition&gt; | Statement / continuation | Contributes std::vector&lt;ApplicationTransition&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | history_; | Statement / continuation | Contributes history_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-80a21d5bff7728"></a>

#### 10.779 Booster_T2/include/booster_t2/arm_state.hpp

- Package and format — · cpp · mode depends on caller. 73 lines.
- Role arm state — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/include/booster_t2/arm_state_formatter.hpp](#f-7640f7f3f90aea), [Booster_T2/include/booster_t2/arm_state_monitor.hpp](#f-8290a0820cb8df), [Booster_T2/include/booster_t2/arm_state_service.hpp](#f-934312b0bc9e21), [Booster_T2/include/booster_t2/arm_state_source.hpp](#f-77c7c07e50887e), [Booster_T2/include/booster_t2/arm_state_store.hpp](#f-1555367505319e), [Booster_T2/include/booster_t2/arm_state_validator.hpp](part_075.md#f-a1f5012ba642c1), [Booster_T2/src/core/arm_state.cpp](part_077.md#f-6445f8b4eabee7).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstddef>
    4  #include <cstdint>
    5  #include <string>
    6  #include <vector>
    7  
    8  namespace booster_t2 {
    9  
   10  enum class ArmSide
   11  {
   12      LEFT = 0,
   13      RIGHT
   14  };
   15  
   16  enum class ArmStateHealth
   17  {
   18      UNKNOWN = 0,
   19      OK,
   20      STALE,
   21      DISCONNECTED,
   22      INVALID
   23  };
   24  
   25  const char* armSideToString(
   26      ArmSide side);
   27  
   28  const char* armStateHealthToString(
   29      ArmStateHealth health);
   30  
   31  struct ArmJointState
   32  {
   33      std::size_t joint_index = 0;
   34  
   35      std::string name;
   36  
   37      /*
   38       * These names intentionally match the Booster
   39       * MotorState accessors already used in Section 08.
   40       *
   41       * Physical units are NOT asserted in Section 19.
   42       */
   43      double dq = 0.0;
   44      double ddq = 0.0;
   45      double tau_est = 0.0;
   46  
   47      bool valid = false;
   48  };
   49  
   50  struct ArmState
   51  {
   52      bool connected = false;
   53      bool valid = false;
   54  
   55      uint64_t sequence = 0;
   56      uint64_t timestamp_ns = 0;
   57      uint64_t age_ns = 0;
   58  
   59      ArmStateHealth health =
   60          ArmStateHealth::UNKNOWN;
   61  
   62      std::vector<ArmJointState> left;
   63      std::vector<ArmJointState> right;
   64  
   65      std::string source;
   66      std::string message;
   67  };
   68  
   69  constexpr std::size_t kT2ArmJointCountPerSide = 7;
   70  constexpr std::size_t kT2ArmJointCountTotal = 14;
   71  constexpr std::size_t kT2JointCount = 29;
   72  
   73  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstddef&gt; | Preprocessor directive | Applies #include &lt;cstddef&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | enum class ArmSide | Type, namespace or function declaration | Introduces enum class ArmSide. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | LEFT = 0, | Assignment / declaration | Sets or initializes state with LEFT = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | RIGHT | Statement / continuation | Contributes RIGHT to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | enum class ArmStateHealth | Type, namespace or function declaration | Introduces enum class ArmStateHealth. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | UNKNOWN = 0, | Assignment / declaration | Sets or initializes state with UNKNOWN = 0,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | OK, | Statement / continuation | Contributes OK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | STALE, | Statement / continuation | Contributes STALE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | DISCONNECTED, | Statement / continuation | Contributes DISCONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | INVALID | Statement / continuation | Contributes INVALID to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | const char* armSideToString( | Call, signature or argument list | Uses armSideToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | armSideToString |
| 26 | ArmSide side); | Statement / continuation | Contributes ArmSide side); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | const char* armStateHealthToString( | Call, signature or argument list | Uses armStateHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | armStateHealthToString |
| 29 | ArmStateHealth health); | Statement / continuation | Contributes ArmStateHealth health); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | struct ArmJointState | Type, namespace or function declaration | Introduces struct ArmJointState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | std::size_t joint_index = 0; | Assignment / declaration | Sets or initializes state with std::size_t joint_index = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | std::string name; | Statement / continuation | Contributes std::string name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | * These names intentionally match the Booster | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | * MotorState accessors already used in Section 08. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | * Physical units are NOT asserted in Section 19. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | double dq = 0.0; | Assignment / declaration | Sets or initializes state with double dq = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | double ddq = 0.0; | Assignment / declaration | Sets or initializes state with double ddq = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | double tau_est = 0.0; | Assignment / declaration | Sets or initializes state with double tau_est = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | struct ArmState | Type, namespace or function declaration | Introduces struct ArmState. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 51 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | bool connected = false; | Assignment / declaration | Sets or initializes state with bool connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | uint64_t sequence = 0; | Assignment / declaration | Sets or initializes state with uint64_t sequence = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | uint64_t timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | uint64_t age_ns = 0; | Assignment / declaration | Sets or initializes state with uint64_t age_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | ArmStateHealth health = | Statement / continuation | Contributes ArmStateHealth health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | ArmStateHealth::UNKNOWN; | Statement / continuation | Contributes ArmStateHealth::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | std::vector&lt;ArmJointState&gt; left; | Statement / continuation | Contributes std::vector&lt;ArmJointState&gt; left; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | std::vector&lt;ArmJointState&gt; right; | Statement / continuation | Contributes std::vector&lt;ArmJointState&gt; right; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | std::string source; | Statement / continuation | Contributes std::string source; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | std::string message; | Statement / continuation | Contributes std::string message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | constexpr std::size_t kT2ArmJointCountPerSide = 7; | Assignment / declaration | Sets or initializes state with constexpr std::size_t kT2ArmJointCountPerSide = 7;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | constexpr std::size_t kT2ArmJointCountTotal = 14; | Assignment / declaration | Sets or initializes state with constexpr std::size_t kT2ArmJointCountTotal = 14;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | constexpr std::size_t kT2JointCount = 29; | Assignment / declaration | Sets or initializes state with constexpr std::size_t kT2JointCount = 29;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-7640f7f3f90aea"></a>

#### 10.780 Booster_T2/include/booster_t2/arm_state_formatter.hpp

- Package and format — · cpp · mode depends on caller. 19 lines.
- Role arm state formatter — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/arm_state.hpp](#f-80a21d5bff7728).
- Referenced by [Booster_T2/src/core/arm_state_formatter.cpp](part_077.md#f-347626189a233f), [Booster_T2/tests/test_arm_state.cpp](part_082.md#f-8f027ab20e323c), [Booster_T2/tools/booster_arm_state.cpp](part_085.md#f-83e2272701c0a8).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2/arm_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class ArmStateFormatter
   10  {
   11  public:
   12      std::string toText(
   13          const ArmState& state) const;
   14  
   15      std::string toJson(
   16          const ArmState& state) const;
   17  };
   18  
   19  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/arm_state.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class ArmStateFormatter | Type, namespace or function declaration | Introduces class ArmStateFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | std::string toText( | Call, signature or argument list | Uses toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toText |
| 13 | const ArmState& state) const; | Statement / continuation | Contributes const ArmState& state) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | std::string toJson( | Call, signature or argument list | Uses toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toJson |
| 16 | const ArmState& state) const; | Statement / continuation | Contributes const ArmState& state) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-8290a0820cb8df"></a>

#### 10.781 Booster_T2/include/booster_t2/arm_state_monitor.hpp

- Package and format — · cpp · mode depends on caller. 31 lines.
- Role arm state monitor — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/arm_state.hpp](#f-80a21d5bff7728).
- Referenced by [Booster_T2/src/core/arm_state_monitor.cpp](part_077.md#f-6d489a5d471aa2), [Booster_T2/tests/test_arm_state.cpp](part_082.md#f-8f027ab20e323c).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <cstdint>
    4  
    5  #include "booster_t2/arm_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  struct ArmStateMonitorConfig
   10  {
   11      uint64_t stale_after_ns =
   12          1000000000ULL;
   13  };
   14  
   15  class ArmStateMonitor
   16  {
   17  public:
   18      explicit ArmStateMonitor(
   19          const ArmStateMonitorConfig& config =
   20              ArmStateMonitorConfig{});
   21  
   22      ArmStateHealth evaluate(
   23          bool connected,
   24          bool valid,
   25          uint64_t age_ns) const;
   26  
   27  private:
   28      ArmStateMonitorConfig config_;
   29  };
   30  
   31  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/arm_state.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | struct ArmStateMonitorConfig | Type, namespace or function declaration | Introduces struct ArmStateMonitorConfig. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | uint64_t stale_after_ns = | Statement / continuation | Contributes uint64_t stale_after_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | 1000000000ULL; | Statement / continuation | Contributes 1000000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | class ArmStateMonitor | Type, namespace or function declaration | Introduces class ArmStateMonitor. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | explicit ArmStateMonitor( | Call, signature or argument list | Uses ArmStateMonitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ArmStateMonitor |
| 19 | const ArmStateMonitorConfig& config = | Statement / continuation | Contributes const ArmStateMonitorConfig& config = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | ArmStateMonitorConfig{}); | Statement / continuation | Contributes ArmStateMonitorConfig{}); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | ArmStateHealth evaluate( | Call, signature or argument list | Uses evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluate |
| 23 | bool connected, | Statement / continuation | Contributes bool connected, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | bool valid, | Statement / continuation | Contributes bool valid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | uint64_t age_ns) const; | Statement / continuation | Contributes uint64_t age_ns) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ArmStateMonitorConfig config_; | Statement / continuation | Contributes ArmStateMonitorConfig config_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-934312b0bc9e21"></a>

#### 10.782 Booster_T2/include/booster_t2/arm_state_service.hpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role arm state service — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/arm_state.hpp](#f-80a21d5bff7728), [Booster_T2/include/booster_t2/arm_state_source.hpp](#f-77c7c07e50887e).
- Referenced by [Booster_T2/src/core/arm_state_service.cpp](part_077.md#f-834806b051cd4a), [Booster_T2/tests/test_arm_state.cpp](part_082.md#f-8f027ab20e323c), [Booster_T2/tools/booster_arm_state.cpp](part_085.md#f-83e2272701c0a8).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/arm_state.hpp"
    4  #include "booster_t2/arm_state_source.hpp"
    5  
    6  namespace booster_t2 {
    7  
    8  class ArmStateService
    9  {
   10  public:
   11      bool read(
   12          ArmStateSource& source,
   13          ArmState& state) const;
   14  };
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/arm_state.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/arm_state_source.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | class ArmStateService | Type, namespace or function declaration | Introduces class ArmStateService. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | bool read( | Call, signature or argument list | Uses read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | read |
| 12 | ArmStateSource& source, | Statement / continuation | Contributes ArmStateSource& source, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ArmState& state) const; | Statement / continuation | Contributes ArmState& state) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-77c7c07e50887e"></a>

#### 10.783 Booster_T2/include/booster_t2/arm_state_source.hpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role arm state source — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/arm_state.hpp](#f-80a21d5bff7728).
- Referenced by [Booster_T2/include/booster_t2/arm_state_service.hpp](#f-934312b0bc9e21), [Booster_T2/include/booster_t2/mock_arm_state_source.hpp](part_075.md#f-52e40df4752307).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_t2/arm_state.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  class ArmStateSource
    8  {
    9  public:
   10      virtual ~ArmStateSource() = default;
   11  
   12      virtual bool read(
   13          ArmState& state) = 0;
   14  };
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/arm_state.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | class ArmStateSource | Type, namespace or function declaration | Introduces class ArmStateSource. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | virtual ~ArmStateSource() = default; | Assignment / declaration | Sets or initializes state with virtual ~ArmStateSource() = default;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | virtual bool read( | Call, signature or argument list | Uses read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | read |
| 13 | ArmState& state) = 0; | Assignment / declaration | Sets or initializes state with ArmState& state) = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1555367505319e"></a>

#### 10.784 Booster_T2/include/booster_t2/arm_state_store.hpp

- Package and format — · cpp · mode depends on caller. 25 lines.
- Role arm state store — C++ declarations, data types or reusable native interfaces.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/include/booster_t2/arm_state.hpp](#f-80a21d5bff7728).
- Referenced by [Booster_T2/src/core/arm_state_store.cpp](part_077.md#f-11db353c689f34), [Booster_T2/tests/test_arm_state.cpp](part_082.md#f-8f027ab20e323c).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <mutex>
    4  
    5  #include "booster_t2/arm_state.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  class ArmStateStore
   10  {
   11  public:
   12      void update(
   13          const ArmState& state);
   14  
   15      ArmState snapshot() const;
   16  
   17      void clear();
   18  
   19  private:
   20      mutable std::mutex mutex_;
   21  
   22      ArmState state_;
   23  };
   24  
   25  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;mutex&gt; | Preprocessor directive | Applies #include &lt;mutex&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/arm_state.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | class ArmStateStore | Type, namespace or function declaration | Introduces class ArmStateStore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | void update( | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 13 | const ArmState& state); | Statement / continuation | Contributes const ArmState& state); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | ArmState snapshot() const; | Call, signature or argument list | Uses snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | void clear(); | Call, signature or argument list | Uses clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clear |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | mutable std::mutex mutex_; | Statement / continuation | Contributes mutable std::mutex mutex_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | ArmState state_; | Statement / continuation | Contributes ArmState state_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

