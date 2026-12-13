#include <cmath>
#include <iostream>
#include <optional>

#include <gz/gui/Application.hh>
#include <gz/gui/GuiEvents.hh>
#include <gz/gui/MainWindow.hh>
#include <gz/gui/Plugin.hh>
#include <gz/msgs/vector3d.pb.h>
#include <gz/plugin/Register.hh>
#include <gz/transport/Node.hh>

class GazeboWalkGoal : public gz::gui::Plugin
{
  public: void LoadConfig(const tinyxml2::XMLElement *) override
  {
    this->title = "Click to walk";
    this->publisher = this->node.Advertise<gz::msgs::Vector3d>(
        "/booster_t2/gazebo/walk_goal");
    auto *window = gz::gui::App()->findChild<gz::gui::MainWindow *>();
    if (window && this->publisher)
    {
      window->installEventFilter(this);
      std::cout << "Gazebo floor-click goal input ready." << std::endl;
    }
  }

  protected: bool eventFilter(QObject *, QEvent *event) override
  {
    if (event->type() == gz::gui::events::MousePressOnScene::kType)
    {
      const auto &mouse = static_cast<gz::gui::events::MousePressOnScene *>(event)->Mouse();
      if (mouse.Button() == gz::common::MouseEvent::LEFT)
        this->press = mouse.Pos();
    }
    else if (event->type() == gz::gui::events::LeftClickToScene::kType)
    {
      this->point = static_cast<gz::gui::events::LeftClickToScene *>(event)->Point();
    }
    else if (event->type() == gz::gui::events::LeftClickOnScene::kType)
    {
      const auto &mouse = static_cast<gz::gui::events::LeftClickOnScene *>(event)->Mouse();
      const bool click = this->press && mouse.Pos().Distance(*this->press) <= 4;
      this->press.reset();
      if (click && !mouse.Dragging() &&
          !mouse.Shift() && !mouse.Control() && !mouse.Alt() &&
          this->point.IsFinite() && std::abs(this->point.Z()) < 0.15)
      {
        gz::msgs::Vector3d message;
        message.set_x(this->point.X());
        message.set_y(this->point.Y());
        message.set_z(this->point.Z());
        this->publisher.Publish(message);
      }
    }
    return false;
  }

  private: gz::transport::Node node;
  private: gz::transport::Node::Publisher publisher;
  private: gz::math::Vector3d point;
  private: std::optional<gz::math::Vector2i> press;
};

GZ_ADD_PLUGIN(GazeboWalkGoal, gz::gui::Plugin)
