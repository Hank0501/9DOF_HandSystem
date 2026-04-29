// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from robot_interfaces:srv/ThumbSensorSetting.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__SRV__DETAIL__THUMB_SENSOR_SETTING__STRUCT_HPP_
#define ROBOT_INTERFACES__SRV__DETAIL__THUMB_SENSOR_SETTING__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__robot_interfaces__srv__ThumbSensorSetting_Request __attribute__((deprecated))
#else
# define DEPRECATED__robot_interfaces__srv__ThumbSensorSetting_Request __declspec(deprecated)
#endif

namespace robot_interfaces
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct ThumbSensorSetting_Request_
{
  using Type = ThumbSensorSetting_Request_<ContainerAllocator>;

  explicit ThumbSensorSetting_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->sensor_mode = 0;
    }
  }

  explicit ThumbSensorSetting_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->sensor_mode = 0;
    }
  }

  // field types and members
  using _sensor_mode_type =
    uint8_t;
  _sensor_mode_type sensor_mode;

  // setters for named parameter idiom
  Type & set__sensor_mode(
    const uint8_t & _arg)
  {
    this->sensor_mode = _arg;
    return *this;
  }

  // constant declarations
  static constexpr uint8_t IDLE =
    0u;
  static constexpr uint8_t MARKER_ONLY =
    2u;
  static constexpr uint8_t TRANSPARNET_ONLY =
    3u;
  static constexpr uint8_t FUSION =
    4u;

  // pointer types
  using RawPtr =
    robot_interfaces::srv::ThumbSensorSetting_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const robot_interfaces::srv::ThumbSensorSetting_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<robot_interfaces::srv::ThumbSensorSetting_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<robot_interfaces::srv::ThumbSensorSetting_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::srv::ThumbSensorSetting_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::srv::ThumbSensorSetting_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::srv::ThumbSensorSetting_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::srv::ThumbSensorSetting_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<robot_interfaces::srv::ThumbSensorSetting_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<robot_interfaces::srv::ThumbSensorSetting_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__robot_interfaces__srv__ThumbSensorSetting_Request
    std::shared_ptr<robot_interfaces::srv::ThumbSensorSetting_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__robot_interfaces__srv__ThumbSensorSetting_Request
    std::shared_ptr<robot_interfaces::srv::ThumbSensorSetting_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ThumbSensorSetting_Request_ & other) const
  {
    if (this->sensor_mode != other.sensor_mode) {
      return false;
    }
    return true;
  }
  bool operator!=(const ThumbSensorSetting_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ThumbSensorSetting_Request_

// alias to use template instance with default allocator
using ThumbSensorSetting_Request =
  robot_interfaces::srv::ThumbSensorSetting_Request_<std::allocator<void>>;

// constant definitions
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t ThumbSensorSetting_Request_<ContainerAllocator>::IDLE;
#endif  // __cplusplus < 201703L
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t ThumbSensorSetting_Request_<ContainerAllocator>::MARKER_ONLY;
#endif  // __cplusplus < 201703L
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t ThumbSensorSetting_Request_<ContainerAllocator>::TRANSPARNET_ONLY;
#endif  // __cplusplus < 201703L
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t ThumbSensorSetting_Request_<ContainerAllocator>::FUSION;
#endif  // __cplusplus < 201703L

}  // namespace srv

}  // namespace robot_interfaces


#ifndef _WIN32
# define DEPRECATED__robot_interfaces__srv__ThumbSensorSetting_Response __attribute__((deprecated))
#else
# define DEPRECATED__robot_interfaces__srv__ThumbSensorSetting_Response __declspec(deprecated)
#endif

namespace robot_interfaces
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct ThumbSensorSetting_Response_
{
  using Type = ThumbSensorSetting_Response_<ContainerAllocator>;

  explicit ThumbSensorSetting_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
    }
  }

  explicit ThumbSensorSetting_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
    }
  }

  // field types and members
  using _success_type =
    bool;
  _success_type success;

  // setters for named parameter idiom
  Type & set__success(
    const bool & _arg)
  {
    this->success = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    robot_interfaces::srv::ThumbSensorSetting_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const robot_interfaces::srv::ThumbSensorSetting_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<robot_interfaces::srv::ThumbSensorSetting_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<robot_interfaces::srv::ThumbSensorSetting_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::srv::ThumbSensorSetting_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::srv::ThumbSensorSetting_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      robot_interfaces::srv::ThumbSensorSetting_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<robot_interfaces::srv::ThumbSensorSetting_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<robot_interfaces::srv::ThumbSensorSetting_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<robot_interfaces::srv::ThumbSensorSetting_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__robot_interfaces__srv__ThumbSensorSetting_Response
    std::shared_ptr<robot_interfaces::srv::ThumbSensorSetting_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__robot_interfaces__srv__ThumbSensorSetting_Response
    std::shared_ptr<robot_interfaces::srv::ThumbSensorSetting_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ThumbSensorSetting_Response_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    return true;
  }
  bool operator!=(const ThumbSensorSetting_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ThumbSensorSetting_Response_

// alias to use template instance with default allocator
using ThumbSensorSetting_Response =
  robot_interfaces::srv::ThumbSensorSetting_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace robot_interfaces

namespace robot_interfaces
{

namespace srv
{

struct ThumbSensorSetting
{
  using Request = robot_interfaces::srv::ThumbSensorSetting_Request;
  using Response = robot_interfaces::srv::ThumbSensorSetting_Response;
};

}  // namespace srv

}  // namespace robot_interfaces

#endif  // ROBOT_INTERFACES__SRV__DETAIL__THUMB_SENSOR_SETTING__STRUCT_HPP_
