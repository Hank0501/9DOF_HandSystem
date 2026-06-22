// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from robot_interfaces:msg/SensorInfo.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__MSG__DETAIL__SENSOR_INFO__BUILDER_HPP_
#define ROBOT_INTERFACES__MSG__DETAIL__SENSOR_INFO__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "robot_interfaces/msg/detail/sensor_info__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace robot_interfaces
{

namespace msg
{

namespace builder
{

class Init_SensorInfo_middle_wrench_basis
{
public:
  explicit Init_SensorInfo_middle_wrench_basis(::robot_interfaces::msg::SensorInfo & msg)
  : msg_(msg)
  {}
  ::robot_interfaces::msg::SensorInfo middle_wrench_basis(::robot_interfaces::msg::SensorInfo::_middle_wrench_basis_type arg)
  {
    msg_.middle_wrench_basis = std::move(arg);
    return std::move(msg_);
  }

private:
  ::robot_interfaces::msg::SensorInfo msg_;
};

class Init_SensorInfo_index_wrench_basis
{
public:
  explicit Init_SensorInfo_index_wrench_basis(::robot_interfaces::msg::SensorInfo & msg)
  : msg_(msg)
  {}
  Init_SensorInfo_middle_wrench_basis index_wrench_basis(::robot_interfaces::msg::SensorInfo::_index_wrench_basis_type arg)
  {
    msg_.index_wrench_basis = std::move(arg);
    return Init_SensorInfo_middle_wrench_basis(msg_);
  }

private:
  ::robot_interfaces::msg::SensorInfo msg_;
};

class Init_SensorInfo_thumb_wrench_basis
{
public:
  explicit Init_SensorInfo_thumb_wrench_basis(::robot_interfaces::msg::SensorInfo & msg)
  : msg_(msg)
  {}
  Init_SensorInfo_index_wrench_basis thumb_wrench_basis(::robot_interfaces::msg::SensorInfo::_thumb_wrench_basis_type arg)
  {
    msg_.thumb_wrench_basis = std::move(arg);
    return Init_SensorInfo_index_wrench_basis(msg_);
  }

private:
  ::robot_interfaces::msg::SensorInfo msg_;
};

class Init_SensorInfo_is_object_deteced
{
public:
  Init_SensorInfo_is_object_deteced()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_SensorInfo_thumb_wrench_basis is_object_deteced(::robot_interfaces::msg::SensorInfo::_is_object_deteced_type arg)
  {
    msg_.is_object_deteced = std::move(arg);
    return Init_SensorInfo_thumb_wrench_basis(msg_);
  }

private:
  ::robot_interfaces::msg::SensorInfo msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::robot_interfaces::msg::SensorInfo>()
{
  return robot_interfaces::msg::builder::Init_SensorInfo_is_object_deteced();
}

}  // namespace robot_interfaces

#endif  // ROBOT_INTERFACES__MSG__DETAIL__SENSOR_INFO__BUILDER_HPP_
