// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from robot_interfaces:msg/SensorInfo.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__MSG__DETAIL__SENSOR_INFO__STRUCT_HPP_
#define ROBOT_INTERFACES__MSG__DETAIL__SENSOR_INFO__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__robot_interfaces__msg__SensorInfo __attribute__((deprecated))
#else
# define DEPRECATED__robot_interfaces__msg__SensorInfo __declspec(deprecated)
#endif

namespace robot_interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct SensorInfo_
{
  using Type = SensorInfo_<ContainerAllocator>;

  explicit SensorInfo_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->is_object_deteced = false;
      std::fill<typename std::array<bool, 6>::iterator, bool>(this->thumb_wrench_basis.begin(), this->thumb_wrench_basis.end(), false);
      std::fill<typename std::array<bool, 6>::iterator, bool>(this->index_wrench_basis.begin(), this->index_wrench_basis.end(), false);
      std::fill<typename std::array<bool, 6>::iterator, bool>(this->middle_wrench_basis.begin(), this->middle_wrench_basis.end(), false);
    }
  }

  explicit SensorInfo_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : thumb_wrench_basis(_alloc),
    index_wrench_basis(_alloc),
    middle_wrench_basis(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->is_object_deteced = false;
      std::fill<typename std::array<bool, 6>::iterator, bool>(this->thumb_wrench_basis.begin(), this->thumb_wrench_basis.end(), false);
      std::fill<typename std::array<bool, 6>::iterator, bool>(this->index_wrench_basis.begin(), this->index_wrench_basis.end(), false);
      std::fill<typename std::array<bool, 6>::iterator, bool>(this->middle_wrench_basis.begin(), this->middle_wrench_basis.end(), false);
    }
  }

  // field types and members
  using _is_object_deteced_type =
    bool;
  _is_object_deteced_type is_object_deteced;
  using _thumb_wrench_basis_type =
    std::array<bool, 6>;
  _thumb_wrench_basis_type thumb_wrench_basis;
  using _index_wrench_basis_type =
    std::array<bool, 6>;
  _index_wrench_basis_type index_wrench_basis;
  using _middle_wrench_basis_type =
    std::array<bool, 6>;
  _middle_wrench_basis_type middle_wrench_basis;

  // setters for named parameter idiom
  Type & set__is_object_deteced(
    const bool & _arg)
  {
    this->is_object_deteced = _arg;
    return *this;
  }
  Type & set__thumb_wrench_basis(
    const std::array<bool, 6> & _arg)
  {
    this->thumb_wrench_basis = _arg;
    return *this;
  }
  Type & set__index_wrench_basis(
    const std::array<bool, 6> & _arg)
  {
    this->index_wrench_basis = _arg;
    return *this;
  }
  Type & set__middle_wrench_basis(
    const std::array<bool, 6> & _arg)
  {
    this->middle_wrench_basis = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    robot_interfaces::msg::SensorInfo_<ContainerAllocator> *;
  using ConstRawPtr =
    const robot_interfaces::msg::SensorInfo_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<robot_interfaces::msg::SensorInfo_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<robot_interfaces::msg::SensorInfo_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::msg::SensorInfo_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::msg::SensorInfo_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::msg::SensorInfo_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::msg::SensorInfo_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<robot_interfaces::msg::SensorInfo_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<robot_interfaces::msg::SensorInfo_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__robot_interfaces__msg__SensorInfo
    std::shared_ptr<robot_interfaces::msg::SensorInfo_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__robot_interfaces__msg__SensorInfo
    std::shared_ptr<robot_interfaces::msg::SensorInfo_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const SensorInfo_ & other) const
  {
    if (this->is_object_deteced != other.is_object_deteced) {
      return false;
    }
    if (this->thumb_wrench_basis != other.thumb_wrench_basis) {
      return false;
    }
    if (this->index_wrench_basis != other.index_wrench_basis) {
      return false;
    }
    if (this->middle_wrench_basis != other.middle_wrench_basis) {
      return false;
    }
    return true;
  }
  bool operator!=(const SensorInfo_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct SensorInfo_

// alias to use template instance with default allocator
using SensorInfo =
  robot_interfaces::msg::SensorInfo_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace robot_interfaces

#endif  // ROBOT_INTERFACES__MSG__DETAIL__SENSOR_INFO__STRUCT_HPP_
