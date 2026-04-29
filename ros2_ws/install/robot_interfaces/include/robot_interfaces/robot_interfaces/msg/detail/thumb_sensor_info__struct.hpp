// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from robot_interfaces:msg/ThumbSensorInfo.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__MSG__DETAIL__THUMB_SENSOR_INFO__STRUCT_HPP_
#define ROBOT_INTERFACES__MSG__DETAIL__THUMB_SENSOR_INFO__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__robot_interfaces__msg__ThumbSensorInfo __attribute__((deprecated))
#else
# define DEPRECATED__robot_interfaces__msg__ThumbSensorInfo __declspec(deprecated)
#endif

namespace robot_interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct ThumbSensorInfo_
{
  using Type = ThumbSensorInfo_<ContainerAllocator>;

  explicit ThumbSensorInfo_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      std::fill<typename std::array<bool, 6>::iterator, bool>(this->wrench_basis.begin(), this->wrench_basis.end(), false);
      this->tf_sensc_x = 0.0;
      this->tf_sensc_y = 0.0;
      this->tf_sensc_z = 0.0;
      this->tf_sensc_roll = 0.0;
      this->tf_sensc_pitch = 0.0;
      this->tf_sensc_yaw = 0.0;
      this->tf_bc_x = 0.0;
      this->tf_bc_y = 0.0;
      this->tf_bc_z = 0.0;
      this->tf_bc_roll = 0.0;
      this->tf_bc_pitch = 0.0;
      this->tf_bc_yaw = 0.0;
    }
  }

  explicit ThumbSensorInfo_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : wrench_basis(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      std::fill<typename std::array<bool, 6>::iterator, bool>(this->wrench_basis.begin(), this->wrench_basis.end(), false);
      this->tf_sensc_x = 0.0;
      this->tf_sensc_y = 0.0;
      this->tf_sensc_z = 0.0;
      this->tf_sensc_roll = 0.0;
      this->tf_sensc_pitch = 0.0;
      this->tf_sensc_yaw = 0.0;
      this->tf_bc_x = 0.0;
      this->tf_bc_y = 0.0;
      this->tf_bc_z = 0.0;
      this->tf_bc_roll = 0.0;
      this->tf_bc_pitch = 0.0;
      this->tf_bc_yaw = 0.0;
    }
  }

  // field types and members
  using _wrench_basis_type =
    std::array<bool, 6>;
  _wrench_basis_type wrench_basis;
  using _tf_sensc_x_type =
    double;
  _tf_sensc_x_type tf_sensc_x;
  using _tf_sensc_y_type =
    double;
  _tf_sensc_y_type tf_sensc_y;
  using _tf_sensc_z_type =
    double;
  _tf_sensc_z_type tf_sensc_z;
  using _tf_sensc_roll_type =
    double;
  _tf_sensc_roll_type tf_sensc_roll;
  using _tf_sensc_pitch_type =
    double;
  _tf_sensc_pitch_type tf_sensc_pitch;
  using _tf_sensc_yaw_type =
    double;
  _tf_sensc_yaw_type tf_sensc_yaw;
  using _tf_bc_x_type =
    double;
  _tf_bc_x_type tf_bc_x;
  using _tf_bc_y_type =
    double;
  _tf_bc_y_type tf_bc_y;
  using _tf_bc_z_type =
    double;
  _tf_bc_z_type tf_bc_z;
  using _tf_bc_roll_type =
    double;
  _tf_bc_roll_type tf_bc_roll;
  using _tf_bc_pitch_type =
    double;
  _tf_bc_pitch_type tf_bc_pitch;
  using _tf_bc_yaw_type =
    double;
  _tf_bc_yaw_type tf_bc_yaw;

  // setters for named parameter idiom
  Type & set__wrench_basis(
    const std::array<bool, 6> & _arg)
  {
    this->wrench_basis = _arg;
    return *this;
  }
  Type & set__tf_sensc_x(
    const double & _arg)
  {
    this->tf_sensc_x = _arg;
    return *this;
  }
  Type & set__tf_sensc_y(
    const double & _arg)
  {
    this->tf_sensc_y = _arg;
    return *this;
  }
  Type & set__tf_sensc_z(
    const double & _arg)
  {
    this->tf_sensc_z = _arg;
    return *this;
  }
  Type & set__tf_sensc_roll(
    const double & _arg)
  {
    this->tf_sensc_roll = _arg;
    return *this;
  }
  Type & set__tf_sensc_pitch(
    const double & _arg)
  {
    this->tf_sensc_pitch = _arg;
    return *this;
  }
  Type & set__tf_sensc_yaw(
    const double & _arg)
  {
    this->tf_sensc_yaw = _arg;
    return *this;
  }
  Type & set__tf_bc_x(
    const double & _arg)
  {
    this->tf_bc_x = _arg;
    return *this;
  }
  Type & set__tf_bc_y(
    const double & _arg)
  {
    this->tf_bc_y = _arg;
    return *this;
  }
  Type & set__tf_bc_z(
    const double & _arg)
  {
    this->tf_bc_z = _arg;
    return *this;
  }
  Type & set__tf_bc_roll(
    const double & _arg)
  {
    this->tf_bc_roll = _arg;
    return *this;
  }
  Type & set__tf_bc_pitch(
    const double & _arg)
  {
    this->tf_bc_pitch = _arg;
    return *this;
  }
  Type & set__tf_bc_yaw(
    const double & _arg)
  {
    this->tf_bc_yaw = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    robot_interfaces::msg::ThumbSensorInfo_<ContainerAllocator> *;
  using ConstRawPtr =
    const robot_interfaces::msg::ThumbSensorInfo_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<robot_interfaces::msg::ThumbSensorInfo_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<robot_interfaces::msg::ThumbSensorInfo_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::msg::ThumbSensorInfo_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::msg::ThumbSensorInfo_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::msg::ThumbSensorInfo_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::msg::ThumbSensorInfo_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<robot_interfaces::msg::ThumbSensorInfo_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<robot_interfaces::msg::ThumbSensorInfo_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__robot_interfaces__msg__ThumbSensorInfo
    std::shared_ptr<robot_interfaces::msg::ThumbSensorInfo_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__robot_interfaces__msg__ThumbSensorInfo
    std::shared_ptr<robot_interfaces::msg::ThumbSensorInfo_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ThumbSensorInfo_ & other) const
  {
    if (this->wrench_basis != other.wrench_basis) {
      return false;
    }
    if (this->tf_sensc_x != other.tf_sensc_x) {
      return false;
    }
    if (this->tf_sensc_y != other.tf_sensc_y) {
      return false;
    }
    if (this->tf_sensc_z != other.tf_sensc_z) {
      return false;
    }
    if (this->tf_sensc_roll != other.tf_sensc_roll) {
      return false;
    }
    if (this->tf_sensc_pitch != other.tf_sensc_pitch) {
      return false;
    }
    if (this->tf_sensc_yaw != other.tf_sensc_yaw) {
      return false;
    }
    if (this->tf_bc_x != other.tf_bc_x) {
      return false;
    }
    if (this->tf_bc_y != other.tf_bc_y) {
      return false;
    }
    if (this->tf_bc_z != other.tf_bc_z) {
      return false;
    }
    if (this->tf_bc_roll != other.tf_bc_roll) {
      return false;
    }
    if (this->tf_bc_pitch != other.tf_bc_pitch) {
      return false;
    }
    if (this->tf_bc_yaw != other.tf_bc_yaw) {
      return false;
    }
    return true;
  }
  bool operator!=(const ThumbSensorInfo_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ThumbSensorInfo_

// alias to use template instance with default allocator
using ThumbSensorInfo =
  robot_interfaces::msg::ThumbSensorInfo_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace robot_interfaces

#endif  // ROBOT_INTERFACES__MSG__DETAIL__THUMB_SENSOR_INFO__STRUCT_HPP_
