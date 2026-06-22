// generated from rosidl_typesupport_fastrtps_cpp/resource/idl__type_support.cpp.em
// with input from robot_interfaces:msg/SensorInfo.idl
// generated code does not contain a copyright notice
#include "robot_interfaces/msg/detail/sensor_info__rosidl_typesupport_fastrtps_cpp.hpp"
#include "robot_interfaces/msg/detail/sensor_info__struct.hpp"

#include <limits>
#include <stdexcept>
#include <string>
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_fastrtps_cpp/identifier.hpp"
#include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
#include "rosidl_typesupport_fastrtps_cpp/message_type_support_decl.hpp"
#include "rosidl_typesupport_fastrtps_cpp/wstring_conversion.hpp"
#include "fastcdr/Cdr.h"


// forward declaration of message dependencies and their conversion functions

namespace robot_interfaces
{

namespace msg
{

namespace typesupport_fastrtps_cpp
{

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_robot_interfaces
cdr_serialize(
  const robot_interfaces::msg::SensorInfo & ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Member: is_object_deteced
  cdr << (ros_message.is_object_deteced ? true : false);
  // Member: thumb_wrench_basis
  {
    cdr << ros_message.thumb_wrench_basis;
  }
  // Member: index_wrench_basis
  {
    cdr << ros_message.index_wrench_basis;
  }
  // Member: middle_wrench_basis
  {
    cdr << ros_message.middle_wrench_basis;
  }
  return true;
}

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_robot_interfaces
cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  robot_interfaces::msg::SensorInfo & ros_message)
{
  // Member: is_object_deteced
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message.is_object_deteced = tmp ? true : false;
  }

  // Member: thumb_wrench_basis
  {
    cdr >> ros_message.thumb_wrench_basis;
  }

  // Member: index_wrench_basis
  {
    cdr >> ros_message.index_wrench_basis;
  }

  // Member: middle_wrench_basis
  {
    cdr >> ros_message.middle_wrench_basis;
  }

  return true;
}

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_robot_interfaces
get_serialized_size(
  const robot_interfaces::msg::SensorInfo & ros_message,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Member: is_object_deteced
  {
    size_t item_size = sizeof(ros_message.is_object_deteced);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: thumb_wrench_basis
  {
    size_t array_size = 6;
    size_t item_size = sizeof(ros_message.thumb_wrench_basis[0]);
    current_alignment += array_size * item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: index_wrench_basis
  {
    size_t array_size = 6;
    size_t item_size = sizeof(ros_message.index_wrench_basis[0]);
    current_alignment += array_size * item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: middle_wrench_basis
  {
    size_t array_size = 6;
    size_t item_size = sizeof(ros_message.middle_wrench_basis[0]);
    current_alignment += array_size * item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_robot_interfaces
max_serialized_size_SensorInfo(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;


  // Member: is_object_deteced
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Member: thumb_wrench_basis
  {
    size_t array_size = 6;

    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Member: index_wrench_basis
  {
    size_t array_size = 6;

    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Member: middle_wrench_basis
  {
    size_t array_size = 6;

    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = robot_interfaces::msg::SensorInfo;
    is_plain =
      (
      offsetof(DataType, middle_wrench_basis) +
      last_member_size
      ) == ret_val;
  }

  return ret_val;
}

static bool _SensorInfo__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  auto typed_message =
    static_cast<const robot_interfaces::msg::SensorInfo *>(
    untyped_ros_message);
  return cdr_serialize(*typed_message, cdr);
}

static bool _SensorInfo__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  auto typed_message =
    static_cast<robot_interfaces::msg::SensorInfo *>(
    untyped_ros_message);
  return cdr_deserialize(cdr, *typed_message);
}

static uint32_t _SensorInfo__get_serialized_size(
  const void * untyped_ros_message)
{
  auto typed_message =
    static_cast<const robot_interfaces::msg::SensorInfo *>(
    untyped_ros_message);
  return static_cast<uint32_t>(get_serialized_size(*typed_message, 0));
}

static size_t _SensorInfo__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_SensorInfo(full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

static message_type_support_callbacks_t _SensorInfo__callbacks = {
  "robot_interfaces::msg",
  "SensorInfo",
  _SensorInfo__cdr_serialize,
  _SensorInfo__cdr_deserialize,
  _SensorInfo__get_serialized_size,
  _SensorInfo__max_serialized_size
};

static rosidl_message_type_support_t _SensorInfo__handle = {
  rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
  &_SensorInfo__callbacks,
  get_message_typesupport_handle_function,
};

}  // namespace typesupport_fastrtps_cpp

}  // namespace msg

}  // namespace robot_interfaces

namespace rosidl_typesupport_fastrtps_cpp
{

template<>
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_EXPORT_robot_interfaces
const rosidl_message_type_support_t *
get_message_type_support_handle<robot_interfaces::msg::SensorInfo>()
{
  return &robot_interfaces::msg::typesupport_fastrtps_cpp::_SensorInfo__handle;
}

}  // namespace rosidl_typesupport_fastrtps_cpp

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, robot_interfaces, msg, SensorInfo)() {
  return &robot_interfaces::msg::typesupport_fastrtps_cpp::_SensorInfo__handle;
}

#ifdef __cplusplus
}
#endif
