// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from robot_interfaces:msg/ThumbSensorInfo.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__MSG__DETAIL__THUMB_SENSOR_INFO__BUILDER_HPP_
#define ROBOT_INTERFACES__MSG__DETAIL__THUMB_SENSOR_INFO__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "robot_interfaces/msg/detail/thumb_sensor_info__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace robot_interfaces
{

namespace msg
{

namespace builder
{

class Init_ThumbSensorInfo_tf_bc_yaw
{
public:
  explicit Init_ThumbSensorInfo_tf_bc_yaw(::robot_interfaces::msg::ThumbSensorInfo & msg)
  : msg_(msg)
  {}
  ::robot_interfaces::msg::ThumbSensorInfo tf_bc_yaw(::robot_interfaces::msg::ThumbSensorInfo::_tf_bc_yaw_type arg)
  {
    msg_.tf_bc_yaw = std::move(arg);
    return std::move(msg_);
  }

private:
  ::robot_interfaces::msg::ThumbSensorInfo msg_;
};

class Init_ThumbSensorInfo_tf_bc_pitch
{
public:
  explicit Init_ThumbSensorInfo_tf_bc_pitch(::robot_interfaces::msg::ThumbSensorInfo & msg)
  : msg_(msg)
  {}
  Init_ThumbSensorInfo_tf_bc_yaw tf_bc_pitch(::robot_interfaces::msg::ThumbSensorInfo::_tf_bc_pitch_type arg)
  {
    msg_.tf_bc_pitch = std::move(arg);
    return Init_ThumbSensorInfo_tf_bc_yaw(msg_);
  }

private:
  ::robot_interfaces::msg::ThumbSensorInfo msg_;
};

class Init_ThumbSensorInfo_tf_bc_roll
{
public:
  explicit Init_ThumbSensorInfo_tf_bc_roll(::robot_interfaces::msg::ThumbSensorInfo & msg)
  : msg_(msg)
  {}
  Init_ThumbSensorInfo_tf_bc_pitch tf_bc_roll(::robot_interfaces::msg::ThumbSensorInfo::_tf_bc_roll_type arg)
  {
    msg_.tf_bc_roll = std::move(arg);
    return Init_ThumbSensorInfo_tf_bc_pitch(msg_);
  }

private:
  ::robot_interfaces::msg::ThumbSensorInfo msg_;
};

class Init_ThumbSensorInfo_tf_bc_z
{
public:
  explicit Init_ThumbSensorInfo_tf_bc_z(::robot_interfaces::msg::ThumbSensorInfo & msg)
  : msg_(msg)
  {}
  Init_ThumbSensorInfo_tf_bc_roll tf_bc_z(::robot_interfaces::msg::ThumbSensorInfo::_tf_bc_z_type arg)
  {
    msg_.tf_bc_z = std::move(arg);
    return Init_ThumbSensorInfo_tf_bc_roll(msg_);
  }

private:
  ::robot_interfaces::msg::ThumbSensorInfo msg_;
};

class Init_ThumbSensorInfo_tf_bc_y
{
public:
  explicit Init_ThumbSensorInfo_tf_bc_y(::robot_interfaces::msg::ThumbSensorInfo & msg)
  : msg_(msg)
  {}
  Init_ThumbSensorInfo_tf_bc_z tf_bc_y(::robot_interfaces::msg::ThumbSensorInfo::_tf_bc_y_type arg)
  {
    msg_.tf_bc_y = std::move(arg);
    return Init_ThumbSensorInfo_tf_bc_z(msg_);
  }

private:
  ::robot_interfaces::msg::ThumbSensorInfo msg_;
};

class Init_ThumbSensorInfo_tf_bc_x
{
public:
  explicit Init_ThumbSensorInfo_tf_bc_x(::robot_interfaces::msg::ThumbSensorInfo & msg)
  : msg_(msg)
  {}
  Init_ThumbSensorInfo_tf_bc_y tf_bc_x(::robot_interfaces::msg::ThumbSensorInfo::_tf_bc_x_type arg)
  {
    msg_.tf_bc_x = std::move(arg);
    return Init_ThumbSensorInfo_tf_bc_y(msg_);
  }

private:
  ::robot_interfaces::msg::ThumbSensorInfo msg_;
};

class Init_ThumbSensorInfo_tf_sensc_yaw
{
public:
  explicit Init_ThumbSensorInfo_tf_sensc_yaw(::robot_interfaces::msg::ThumbSensorInfo & msg)
  : msg_(msg)
  {}
  Init_ThumbSensorInfo_tf_bc_x tf_sensc_yaw(::robot_interfaces::msg::ThumbSensorInfo::_tf_sensc_yaw_type arg)
  {
    msg_.tf_sensc_yaw = std::move(arg);
    return Init_ThumbSensorInfo_tf_bc_x(msg_);
  }

private:
  ::robot_interfaces::msg::ThumbSensorInfo msg_;
};

class Init_ThumbSensorInfo_tf_sensc_pitch
{
public:
  explicit Init_ThumbSensorInfo_tf_sensc_pitch(::robot_interfaces::msg::ThumbSensorInfo & msg)
  : msg_(msg)
  {}
  Init_ThumbSensorInfo_tf_sensc_yaw tf_sensc_pitch(::robot_interfaces::msg::ThumbSensorInfo::_tf_sensc_pitch_type arg)
  {
    msg_.tf_sensc_pitch = std::move(arg);
    return Init_ThumbSensorInfo_tf_sensc_yaw(msg_);
  }

private:
  ::robot_interfaces::msg::ThumbSensorInfo msg_;
};

class Init_ThumbSensorInfo_tf_sensc_roll
{
public:
  explicit Init_ThumbSensorInfo_tf_sensc_roll(::robot_interfaces::msg::ThumbSensorInfo & msg)
  : msg_(msg)
  {}
  Init_ThumbSensorInfo_tf_sensc_pitch tf_sensc_roll(::robot_interfaces::msg::ThumbSensorInfo::_tf_sensc_roll_type arg)
  {
    msg_.tf_sensc_roll = std::move(arg);
    return Init_ThumbSensorInfo_tf_sensc_pitch(msg_);
  }

private:
  ::robot_interfaces::msg::ThumbSensorInfo msg_;
};

class Init_ThumbSensorInfo_tf_sensc_z
{
public:
  explicit Init_ThumbSensorInfo_tf_sensc_z(::robot_interfaces::msg::ThumbSensorInfo & msg)
  : msg_(msg)
  {}
  Init_ThumbSensorInfo_tf_sensc_roll tf_sensc_z(::robot_interfaces::msg::ThumbSensorInfo::_tf_sensc_z_type arg)
  {
    msg_.tf_sensc_z = std::move(arg);
    return Init_ThumbSensorInfo_tf_sensc_roll(msg_);
  }

private:
  ::robot_interfaces::msg::ThumbSensorInfo msg_;
};

class Init_ThumbSensorInfo_tf_sensc_y
{
public:
  explicit Init_ThumbSensorInfo_tf_sensc_y(::robot_interfaces::msg::ThumbSensorInfo & msg)
  : msg_(msg)
  {}
  Init_ThumbSensorInfo_tf_sensc_z tf_sensc_y(::robot_interfaces::msg::ThumbSensorInfo::_tf_sensc_y_type arg)
  {
    msg_.tf_sensc_y = std::move(arg);
    return Init_ThumbSensorInfo_tf_sensc_z(msg_);
  }

private:
  ::robot_interfaces::msg::ThumbSensorInfo msg_;
};

class Init_ThumbSensorInfo_tf_sensc_x
{
public:
  explicit Init_ThumbSensorInfo_tf_sensc_x(::robot_interfaces::msg::ThumbSensorInfo & msg)
  : msg_(msg)
  {}
  Init_ThumbSensorInfo_tf_sensc_y tf_sensc_x(::robot_interfaces::msg::ThumbSensorInfo::_tf_sensc_x_type arg)
  {
    msg_.tf_sensc_x = std::move(arg);
    return Init_ThumbSensorInfo_tf_sensc_y(msg_);
  }

private:
  ::robot_interfaces::msg::ThumbSensorInfo msg_;
};

class Init_ThumbSensorInfo_wrench_basis
{
public:
  Init_ThumbSensorInfo_wrench_basis()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ThumbSensorInfo_tf_sensc_x wrench_basis(::robot_interfaces::msg::ThumbSensorInfo::_wrench_basis_type arg)
  {
    msg_.wrench_basis = std::move(arg);
    return Init_ThumbSensorInfo_tf_sensc_x(msg_);
  }

private:
  ::robot_interfaces::msg::ThumbSensorInfo msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::robot_interfaces::msg::ThumbSensorInfo>()
{
  return robot_interfaces::msg::builder::Init_ThumbSensorInfo_wrench_basis();
}

}  // namespace robot_interfaces

#endif  // ROBOT_INTERFACES__MSG__DETAIL__THUMB_SENSOR_INFO__BUILDER_HPP_
