// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from robot_interfaces:msg/CheckHand.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__MSG__DETAIL__CHECK_HAND__STRUCT_HPP_
#define ROBOT_INTERFACES__MSG__DETAIL__CHECK_HAND__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__robot_interfaces__msg__CheckHand __attribute__((deprecated))
#else
# define DEPRECATED__robot_interfaces__msg__CheckHand __declspec(deprecated)
#endif

namespace robot_interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct CheckHand_
{
  using Type = CheckHand_<ContainerAllocator>;

  explicit CheckHand_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->is_online = false;
      this->reaching = 0;
      this->grasping = 0;
      this->gesture = 0;
    }
  }

  explicit CheckHand_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->is_online = false;
      this->reaching = 0;
      this->grasping = 0;
      this->gesture = 0;
    }
  }

  // field types and members
  using _is_online_type =
    bool;
  _is_online_type is_online;
  using _reaching_type =
    uint8_t;
  _reaching_type reaching;
  using _grasping_type =
    uint8_t;
  _grasping_type grasping;
  using _gesture_type =
    uint8_t;
  _gesture_type gesture;

  // setters for named parameter idiom
  Type & set__is_online(
    const bool & _arg)
  {
    this->is_online = _arg;
    return *this;
  }
  Type & set__reaching(
    const uint8_t & _arg)
  {
    this->reaching = _arg;
    return *this;
  }
  Type & set__grasping(
    const uint8_t & _arg)
  {
    this->grasping = _arg;
    return *this;
  }
  Type & set__gesture(
    const uint8_t & _arg)
  {
    this->gesture = _arg;
    return *this;
  }

  // constant declarations
  static constexpr uint8_t NONE =
    0u;
  static constexpr uint8_t RUNNING =
    1u;
  static constexpr uint8_t DONE =
    2u;
  static constexpr uint8_t FAILED =
    3u;
  static constexpr uint8_t CANCELLED =
    4u;
  static constexpr uint8_t UNKNOWN =
    5u;

  // pointer types
  using RawPtr =
    robot_interfaces::msg::CheckHand_<ContainerAllocator> *;
  using ConstRawPtr =
    const robot_interfaces::msg::CheckHand_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<robot_interfaces::msg::CheckHand_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<robot_interfaces::msg::CheckHand_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::msg::CheckHand_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::msg::CheckHand_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::msg::CheckHand_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::msg::CheckHand_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<robot_interfaces::msg::CheckHand_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<robot_interfaces::msg::CheckHand_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__robot_interfaces__msg__CheckHand
    std::shared_ptr<robot_interfaces::msg::CheckHand_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__robot_interfaces__msg__CheckHand
    std::shared_ptr<robot_interfaces::msg::CheckHand_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const CheckHand_ & other) const
  {
    if (this->is_online != other.is_online) {
      return false;
    }
    if (this->reaching != other.reaching) {
      return false;
    }
    if (this->grasping != other.grasping) {
      return false;
    }
    if (this->gesture != other.gesture) {
      return false;
    }
    return true;
  }
  bool operator!=(const CheckHand_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct CheckHand_

// alias to use template instance with default allocator
using CheckHand =
  robot_interfaces::msg::CheckHand_<std::allocator<void>>;

// constant definitions
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t CheckHand_<ContainerAllocator>::NONE;
#endif  // __cplusplus < 201703L
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t CheckHand_<ContainerAllocator>::RUNNING;
#endif  // __cplusplus < 201703L
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t CheckHand_<ContainerAllocator>::DONE;
#endif  // __cplusplus < 201703L
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t CheckHand_<ContainerAllocator>::FAILED;
#endif  // __cplusplus < 201703L
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t CheckHand_<ContainerAllocator>::CANCELLED;
#endif  // __cplusplus < 201703L
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t CheckHand_<ContainerAllocator>::UNKNOWN;
#endif  // __cplusplus < 201703L

}  // namespace msg

}  // namespace robot_interfaces

#endif  // ROBOT_INTERFACES__MSG__DETAIL__CHECK_HAND__STRUCT_HPP_
