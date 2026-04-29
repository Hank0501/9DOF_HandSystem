// generated from rosidl_typesupport_fastrtps_cpp/resource/idl__type_support.cpp.em
// with input from robot_interfaces:msg/ThumbSensorInfo.idl
// generated code does not contain a copyright notice
#include "robot_interfaces/msg/detail/thumb_sensor_info__rosidl_typesupport_fastrtps_cpp.hpp"
#include "robot_interfaces/msg/detail/thumb_sensor_info__struct.hpp"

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
  const robot_interfaces::msg::ThumbSensorInfo & ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Member: wrench_basis
  {
    cdr << ros_message.wrench_basis;
  }
  // Member: tf_sensc_x
  cdr << ros_message.tf_sensc_x;
  // Member: tf_sensc_y
  cdr << ros_message.tf_sensc_y;
  // Member: tf_sensc_z
  cdr << ros_message.tf_sensc_z;
  // Member: tf_sensc_roll
  cdr << ros_message.tf_sensc_roll;
  // Member: tf_sensc_pitch
  cdr << ros_message.tf_sensc_pitch;
  // Member: tf_sensc_yaw
  cdr << ros_message.tf_sensc_yaw;
  // Member: tf_bc_x
  cdr << ros_message.tf_bc_x;
  // Member: tf_bc_y
  cdr << ros_message.tf_bc_y;
  // Member: tf_bc_z
  cdr << ros_message.tf_bc_z;
  // Member: tf_bc_roll
  cdr << ros_message.tf_bc_roll;
  // Member: tf_bc_pitch
  cdr << ros_message.tf_bc_pitch;
  // Member: tf_bc_yaw
  cdr << ros_message.tf_bc_yaw;
  return true;
}

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_robot_interfaces
cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  robot_interfaces::msg::ThumbSensorInfo & ros_message)
{
  // Member: wrench_basis
  {
    cdr >> ros_message.wrench_basis;
  }

  // Member: tf_sensc_x
  cdr >> ros_message.tf_sensc_x;

  // Member: tf_sensc_y
  cdr >> ros_message.tf_sensc_y;

  // Member: tf_sensc_z
  cdr >> ros_message.tf_sensc_z;

  // Member: tf_sensc_roll
  cdr >> ros_message.tf_sensc_roll;

  // Member: tf_sensc_pitch
  cdr >> ros_message.tf_sensc_pitch;

  // Member: tf_sensc_yaw
  cdr >> ros_message.tf_sensc_yaw;

  // Member: tf_bc_x
  cdr >> ros_message.tf_bc_x;

  // Member: tf_bc_y
  cdr >> ros_message.tf_bc_y;

  // Member: tf_bc_z
  cdr >> ros_message.tf_bc_z;

  // Member: tf_bc_roll
  cdr >> ros_message.tf_bc_roll;

  // Member: tf_bc_pitch
  cdr >> ros_message.tf_bc_pitch;

  // Member: tf_bc_yaw
  cdr >> ros_message.tf_bc_yaw;

  return true;
}

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_robot_interfaces
get_serialized_size(
  const robot_interfaces::msg::ThumbSensorInfo & ros_message,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Member: wrench_basis
  {
    size_t array_size = 6;
    size_t item_size = sizeof(ros_message.wrench_basis[0]);
    current_alignment += array_size * item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: tf_sensc_x
  {
    size_t item_size = sizeof(ros_message.tf_sensc_x);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: tf_sensc_y
  {
    size_t item_size = sizeof(ros_message.tf_sensc_y);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: tf_sensc_z
  {
    size_t item_size = sizeof(ros_message.tf_sensc_z);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: tf_sensc_roll
  {
    size_t item_size = sizeof(ros_message.tf_sensc_roll);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: tf_sensc_pitch
  {
    size_t item_size = sizeof(ros_message.tf_sensc_pitch);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: tf_sensc_yaw
  {
    size_t item_size = sizeof(ros_message.tf_sensc_yaw);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: tf_bc_x
  {
    size_t item_size = sizeof(ros_message.tf_bc_x);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: tf_bc_y
  {
    size_t item_size = sizeof(ros_message.tf_bc_y);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: tf_bc_z
  {
    size_t item_size = sizeof(ros_message.tf_bc_z);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: tf_bc_roll
  {
    size_t item_size = sizeof(ros_message.tf_bc_roll);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: tf_bc_pitch
  {
    size_t item_size = sizeof(ros_message.tf_bc_pitch);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: tf_bc_yaw
  {
    size_t item_size = sizeof(ros_message.tf_bc_yaw);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_robot_interfaces
max_serialized_size_ThumbSensorInfo(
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


  // Member: wrench_basis
  {
    size_t array_size = 6;

    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Member: tf_sensc_x
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: tf_sensc_y
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: tf_sensc_z
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: tf_sensc_roll
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: tf_sensc_pitch
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: tf_sensc_yaw
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: tf_bc_x
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: tf_bc_y
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: tf_bc_z
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: tf_bc_roll
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: tf_bc_pitch
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: tf_bc_yaw
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = robot_interfaces::msg::ThumbSensorInfo;
    is_plain =
      (
      offsetof(DataType, tf_bc_yaw) +
      last_member_size
      ) == ret_val;
  }

  return ret_val;
}

static bool _ThumbSensorInfo__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  auto typed_message =
    static_cast<const robot_interfaces::msg::ThumbSensorInfo *>(
    untyped_ros_message);
  return cdr_serialize(*typed_message, cdr);
}

static bool _ThumbSensorInfo__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  auto typed_message =
    static_cast<robot_interfaces::msg::ThumbSensorInfo *>(
    untyped_ros_message);
  return cdr_deserialize(cdr, *typed_message);
}

static uint32_t _ThumbSensorInfo__get_serialized_size(
  const void * untyped_ros_message)
{
  auto typed_message =
    static_cast<const robot_interfaces::msg::ThumbSensorInfo *>(
    untyped_ros_message);
  return static_cast<uint32_t>(get_serialized_size(*typed_message, 0));
}

static size_t _ThumbSensorInfo__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_ThumbSensorInfo(full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

static message_type_support_callbacks_t _ThumbSensorInfo__callbacks = {
  "robot_interfaces::msg",
  "ThumbSensorInfo",
  _ThumbSensorInfo__cdr_serialize,
  _ThumbSensorInfo__cdr_deserialize,
  _ThumbSensorInfo__get_serialized_size,
  _ThumbSensorInfo__max_serialized_size
};

static rosidl_message_type_support_t _ThumbSensorInfo__handle = {
  rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
  &_ThumbSensorInfo__callbacks,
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
get_message_type_support_handle<robot_interfaces::msg::ThumbSensorInfo>()
{
  return &robot_interfaces::msg::typesupport_fastrtps_cpp::_ThumbSensorInfo__handle;
}

}  // namespace rosidl_typesupport_fastrtps_cpp

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, robot_interfaces, msg, ThumbSensorInfo)() {
  return &robot_interfaces::msg::typesupport_fastrtps_cpp::_ThumbSensorInfo__handle;
}

#ifdef __cplusplus
}
#endif
