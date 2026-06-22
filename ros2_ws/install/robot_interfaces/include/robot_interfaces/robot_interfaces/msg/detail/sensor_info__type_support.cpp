// generated from rosidl_typesupport_introspection_cpp/resource/idl__type_support.cpp.em
// with input from robot_interfaces:msg/SensorInfo.idl
// generated code does not contain a copyright notice

#include "array"
#include "cstddef"
#include "string"
#include "vector"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_interface/macros.h"
#include "robot_interfaces/msg/detail/sensor_info__struct.hpp"
#include "rosidl_typesupport_introspection_cpp/field_types.hpp"
#include "rosidl_typesupport_introspection_cpp/identifier.hpp"
#include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
#include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
#include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace robot_interfaces
{

namespace msg
{

namespace rosidl_typesupport_introspection_cpp
{

void SensorInfo_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) robot_interfaces::msg::SensorInfo(_init);
}

void SensorInfo_fini_function(void * message_memory)
{
  auto typed_message = static_cast<robot_interfaces::msg::SensorInfo *>(message_memory);
  typed_message->~SensorInfo();
}

size_t size_function__SensorInfo__thumb_wrench_basis(const void * untyped_member)
{
  (void)untyped_member;
  return 6;
}

const void * get_const_function__SensorInfo__thumb_wrench_basis(const void * untyped_member, size_t index)
{
  const auto & member =
    *reinterpret_cast<const std::array<bool, 6> *>(untyped_member);
  return &member[index];
}

void * get_function__SensorInfo__thumb_wrench_basis(void * untyped_member, size_t index)
{
  auto & member =
    *reinterpret_cast<std::array<bool, 6> *>(untyped_member);
  return &member[index];
}

void fetch_function__SensorInfo__thumb_wrench_basis(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const auto & item = *reinterpret_cast<const bool *>(
    get_const_function__SensorInfo__thumb_wrench_basis(untyped_member, index));
  auto & value = *reinterpret_cast<bool *>(untyped_value);
  value = item;
}

void assign_function__SensorInfo__thumb_wrench_basis(
  void * untyped_member, size_t index, const void * untyped_value)
{
  auto & item = *reinterpret_cast<bool *>(
    get_function__SensorInfo__thumb_wrench_basis(untyped_member, index));
  const auto & value = *reinterpret_cast<const bool *>(untyped_value);
  item = value;
}

size_t size_function__SensorInfo__index_wrench_basis(const void * untyped_member)
{
  (void)untyped_member;
  return 6;
}

const void * get_const_function__SensorInfo__index_wrench_basis(const void * untyped_member, size_t index)
{
  const auto & member =
    *reinterpret_cast<const std::array<bool, 6> *>(untyped_member);
  return &member[index];
}

void * get_function__SensorInfo__index_wrench_basis(void * untyped_member, size_t index)
{
  auto & member =
    *reinterpret_cast<std::array<bool, 6> *>(untyped_member);
  return &member[index];
}

void fetch_function__SensorInfo__index_wrench_basis(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const auto & item = *reinterpret_cast<const bool *>(
    get_const_function__SensorInfo__index_wrench_basis(untyped_member, index));
  auto & value = *reinterpret_cast<bool *>(untyped_value);
  value = item;
}

void assign_function__SensorInfo__index_wrench_basis(
  void * untyped_member, size_t index, const void * untyped_value)
{
  auto & item = *reinterpret_cast<bool *>(
    get_function__SensorInfo__index_wrench_basis(untyped_member, index));
  const auto & value = *reinterpret_cast<const bool *>(untyped_value);
  item = value;
}

size_t size_function__SensorInfo__middle_wrench_basis(const void * untyped_member)
{
  (void)untyped_member;
  return 6;
}

const void * get_const_function__SensorInfo__middle_wrench_basis(const void * untyped_member, size_t index)
{
  const auto & member =
    *reinterpret_cast<const std::array<bool, 6> *>(untyped_member);
  return &member[index];
}

void * get_function__SensorInfo__middle_wrench_basis(void * untyped_member, size_t index)
{
  auto & member =
    *reinterpret_cast<std::array<bool, 6> *>(untyped_member);
  return &member[index];
}

void fetch_function__SensorInfo__middle_wrench_basis(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const auto & item = *reinterpret_cast<const bool *>(
    get_const_function__SensorInfo__middle_wrench_basis(untyped_member, index));
  auto & value = *reinterpret_cast<bool *>(untyped_value);
  value = item;
}

void assign_function__SensorInfo__middle_wrench_basis(
  void * untyped_member, size_t index, const void * untyped_value)
{
  auto & item = *reinterpret_cast<bool *>(
    get_function__SensorInfo__middle_wrench_basis(untyped_member, index));
  const auto & value = *reinterpret_cast<const bool *>(untyped_value);
  item = value;
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember SensorInfo_message_member_array[4] = {
  {
    "is_object_deteced",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces::msg::SensorInfo, is_object_deteced),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "thumb_wrench_basis",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    true,  // is array
    6,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces::msg::SensorInfo, thumb_wrench_basis),  // bytes offset in struct
    nullptr,  // default value
    size_function__SensorInfo__thumb_wrench_basis,  // size() function pointer
    get_const_function__SensorInfo__thumb_wrench_basis,  // get_const(index) function pointer
    get_function__SensorInfo__thumb_wrench_basis,  // get(index) function pointer
    fetch_function__SensorInfo__thumb_wrench_basis,  // fetch(index, &value) function pointer
    assign_function__SensorInfo__thumb_wrench_basis,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "index_wrench_basis",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    true,  // is array
    6,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces::msg::SensorInfo, index_wrench_basis),  // bytes offset in struct
    nullptr,  // default value
    size_function__SensorInfo__index_wrench_basis,  // size() function pointer
    get_const_function__SensorInfo__index_wrench_basis,  // get_const(index) function pointer
    get_function__SensorInfo__index_wrench_basis,  // get(index) function pointer
    fetch_function__SensorInfo__index_wrench_basis,  // fetch(index, &value) function pointer
    assign_function__SensorInfo__index_wrench_basis,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "middle_wrench_basis",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    true,  // is array
    6,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces::msg::SensorInfo, middle_wrench_basis),  // bytes offset in struct
    nullptr,  // default value
    size_function__SensorInfo__middle_wrench_basis,  // size() function pointer
    get_const_function__SensorInfo__middle_wrench_basis,  // get_const(index) function pointer
    get_function__SensorInfo__middle_wrench_basis,  // get(index) function pointer
    fetch_function__SensorInfo__middle_wrench_basis,  // fetch(index, &value) function pointer
    assign_function__SensorInfo__middle_wrench_basis,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers SensorInfo_message_members = {
  "robot_interfaces::msg",  // message namespace
  "SensorInfo",  // message name
  4,  // number of fields
  sizeof(robot_interfaces::msg::SensorInfo),
  SensorInfo_message_member_array,  // message members
  SensorInfo_init_function,  // function to initialize message memory (memory has to be allocated)
  SensorInfo_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t SensorInfo_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &SensorInfo_message_members,
  get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace msg

}  // namespace robot_interfaces


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<robot_interfaces::msg::SensorInfo>()
{
  return &::robot_interfaces::msg::rosidl_typesupport_introspection_cpp::SensorInfo_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, robot_interfaces, msg, SensorInfo)() {
  return &::robot_interfaces::msg::rosidl_typesupport_introspection_cpp::SensorInfo_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif
