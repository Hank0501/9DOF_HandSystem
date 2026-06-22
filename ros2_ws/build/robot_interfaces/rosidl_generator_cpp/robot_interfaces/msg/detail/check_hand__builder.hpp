// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from robot_interfaces:msg/CheckHand.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__MSG__DETAIL__CHECK_HAND__BUILDER_HPP_
#define ROBOT_INTERFACES__MSG__DETAIL__CHECK_HAND__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "robot_interfaces/msg/detail/check_hand__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace robot_interfaces
{

namespace msg
{

namespace builder
{

class Init_CheckHand_gesture
{
public:
  explicit Init_CheckHand_gesture(::robot_interfaces::msg::CheckHand & msg)
  : msg_(msg)
  {}
  ::robot_interfaces::msg::CheckHand gesture(::robot_interfaces::msg::CheckHand::_gesture_type arg)
  {
    msg_.gesture = std::move(arg);
    return std::move(msg_);
  }

private:
  ::robot_interfaces::msg::CheckHand msg_;
};

class Init_CheckHand_grasping
{
public:
  explicit Init_CheckHand_grasping(::robot_interfaces::msg::CheckHand & msg)
  : msg_(msg)
  {}
  Init_CheckHand_gesture grasping(::robot_interfaces::msg::CheckHand::_grasping_type arg)
  {
    msg_.grasping = std::move(arg);
    return Init_CheckHand_gesture(msg_);
  }

private:
  ::robot_interfaces::msg::CheckHand msg_;
};

class Init_CheckHand_reaching
{
public:
  explicit Init_CheckHand_reaching(::robot_interfaces::msg::CheckHand & msg)
  : msg_(msg)
  {}
  Init_CheckHand_grasping reaching(::robot_interfaces::msg::CheckHand::_reaching_type arg)
  {
    msg_.reaching = std::move(arg);
    return Init_CheckHand_grasping(msg_);
  }

private:
  ::robot_interfaces::msg::CheckHand msg_;
};

class Init_CheckHand_is_online
{
public:
  Init_CheckHand_is_online()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_CheckHand_reaching is_online(::robot_interfaces::msg::CheckHand::_is_online_type arg)
  {
    msg_.is_online = std::move(arg);
    return Init_CheckHand_reaching(msg_);
  }

private:
  ::robot_interfaces::msg::CheckHand msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::robot_interfaces::msg::CheckHand>()
{
  return robot_interfaces::msg::builder::Init_CheckHand_is_online();
}

}  // namespace robot_interfaces

#endif  // ROBOT_INTERFACES__MSG__DETAIL__CHECK_HAND__BUILDER_HPP_
