// generated from rosidl_typesupport_fastrtps_c/resource/idl__type_support_c.cpp.em
// with input from robot_interfaces:msg/ThumbSensorInfo.idl
// generated code does not contain a copyright notice
#include "robot_interfaces/msg/detail/thumb_sensor_info__rosidl_typesupport_fastrtps_c.h"


#include <cassert>
#include <limits>
#include <string>
#include "rosidl_typesupport_fastrtps_c/identifier.h"
#include "rosidl_typesupport_fastrtps_c/wstring_conversion.hpp"
#include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
#include "robot_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "robot_interfaces/msg/detail/thumb_sensor_info__struct.h"
#include "robot_interfaces/msg/detail/thumb_sensor_info__functions.h"
#include "fastcdr/Cdr.h"

#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-parameter"
# ifdef __clang__
#  pragma clang diagnostic ignored "-Wdeprecated-register"
#  pragma clang diagnostic ignored "-Wreturn-type-c-linkage"
# endif
#endif
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif


// forward declare type support functions


using _ThumbSensorInfo__ros_msg_type = robot_interfaces__msg__ThumbSensorInfo;

static bool _ThumbSensorInfo__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const _ThumbSensorInfo__ros_msg_type * ros_message = static_cast<const _ThumbSensorInfo__ros_msg_type *>(untyped_ros_message);
  // Field name: wrench_basis
  {
    size_t size = 6;
    auto array_ptr = ros_message->wrench_basis;
    cdr.serializeArray(array_ptr, size);
  }

  // Field name: tf_sensc_x
  {
    cdr << ros_message->tf_sensc_x;
  }

  // Field name: tf_sensc_y
  {
    cdr << ros_message->tf_sensc_y;
  }

  // Field name: tf_sensc_z
  {
    cdr << ros_message->tf_sensc_z;
  }

  // Field name: tf_sensc_roll
  {
    cdr << ros_message->tf_sensc_roll;
  }

  // Field name: tf_sensc_pitch
  {
    cdr << ros_message->tf_sensc_pitch;
  }

  // Field name: tf_sensc_yaw
  {
    cdr << ros_message->tf_sensc_yaw;
  }

  // Field name: tf_bc_x
  {
    cdr << ros_message->tf_bc_x;
  }

  // Field name: tf_bc_y
  {
    cdr << ros_message->tf_bc_y;
  }

  // Field name: tf_bc_z
  {
    cdr << ros_message->tf_bc_z;
  }

  // Field name: tf_bc_roll
  {
    cdr << ros_message->tf_bc_roll;
  }

  // Field name: tf_bc_pitch
  {
    cdr << ros_message->tf_bc_pitch;
  }

  // Field name: tf_bc_yaw
  {
    cdr << ros_message->tf_bc_yaw;
  }

  return true;
}

static bool _ThumbSensorInfo__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  _ThumbSensorInfo__ros_msg_type * ros_message = static_cast<_ThumbSensorInfo__ros_msg_type *>(untyped_ros_message);
  // Field name: wrench_basis
  {
    size_t size = 6;
    auto array_ptr = ros_message->wrench_basis;
    for (size_t i = 0; i < size; ++i) {
      uint8_t tmp;
      cdr >> tmp;
      array_ptr[i] = tmp ? true : false;
    }
  }

  // Field name: tf_sensc_x
  {
    cdr >> ros_message->tf_sensc_x;
  }

  // Field name: tf_sensc_y
  {
    cdr >> ros_message->tf_sensc_y;
  }

  // Field name: tf_sensc_z
  {
    cdr >> ros_message->tf_sensc_z;
  }

  // Field name: tf_sensc_roll
  {
    cdr >> ros_message->tf_sensc_roll;
  }

  // Field name: tf_sensc_pitch
  {
    cdr >> ros_message->tf_sensc_pitch;
  }

  // Field name: tf_sensc_yaw
  {
    cdr >> ros_message->tf_sensc_yaw;
  }

  // Field name: tf_bc_x
  {
    cdr >> ros_message->tf_bc_x;
  }

  // Field name: tf_bc_y
  {
    cdr >> ros_message->tf_bc_y;
  }

  // Field name: tf_bc_z
  {
    cdr >> ros_message->tf_bc_z;
  }

  // Field name: tf_bc_roll
  {
    cdr >> ros_message->tf_bc_roll;
  }

  // Field name: tf_bc_pitch
  {
    cdr >> ros_message->tf_bc_pitch;
  }

  // Field name: tf_bc_yaw
  {
    cdr >> ros_message->tf_bc_yaw;
  }

  return true;
}  // NOLINT(readability/fn_size)

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_robot_interfaces
size_t get_serialized_size_robot_interfaces__msg__ThumbSensorInfo(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _ThumbSensorInfo__ros_msg_type * ros_message = static_cast<const _ThumbSensorInfo__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // field.name wrench_basis
  {
    size_t array_size = 6;
    auto array_ptr = ros_message->wrench_basis;
    (void)array_ptr;
    size_t item_size = sizeof(array_ptr[0]);
    current_alignment += array_size * item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name tf_sensc_x
  {
    size_t item_size = sizeof(ros_message->tf_sensc_x);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name tf_sensc_y
  {
    size_t item_size = sizeof(ros_message->tf_sensc_y);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name tf_sensc_z
  {
    size_t item_size = sizeof(ros_message->tf_sensc_z);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name tf_sensc_roll
  {
    size_t item_size = sizeof(ros_message->tf_sensc_roll);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name tf_sensc_pitch
  {
    size_t item_size = sizeof(ros_message->tf_sensc_pitch);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name tf_sensc_yaw
  {
    size_t item_size = sizeof(ros_message->tf_sensc_yaw);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name tf_bc_x
  {
    size_t item_size = sizeof(ros_message->tf_bc_x);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name tf_bc_y
  {
    size_t item_size = sizeof(ros_message->tf_bc_y);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name tf_bc_z
  {
    size_t item_size = sizeof(ros_message->tf_bc_z);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name tf_bc_roll
  {
    size_t item_size = sizeof(ros_message->tf_bc_roll);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name tf_bc_pitch
  {
    size_t item_size = sizeof(ros_message->tf_bc_pitch);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name tf_bc_yaw
  {
    size_t item_size = sizeof(ros_message->tf_bc_yaw);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}

static uint32_t _ThumbSensorInfo__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_robot_interfaces__msg__ThumbSensorInfo(
      untyped_ros_message, 0));
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_robot_interfaces
size_t max_serialized_size_robot_interfaces__msg__ThumbSensorInfo(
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

  // member: wrench_basis
  {
    size_t array_size = 6;

    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }
  // member: tf_sensc_x
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }
  // member: tf_sensc_y
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }
  // member: tf_sensc_z
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }
  // member: tf_sensc_roll
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }
  // member: tf_sensc_pitch
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }
  // member: tf_sensc_yaw
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }
  // member: tf_bc_x
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }
  // member: tf_bc_y
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }
  // member: tf_bc_z
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }
  // member: tf_bc_roll
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }
  // member: tf_bc_pitch
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }
  // member: tf_bc_yaw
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
    using DataType = robot_interfaces__msg__ThumbSensorInfo;
    is_plain =
      (
      offsetof(DataType, tf_bc_yaw) +
      last_member_size
      ) == ret_val;
  }

  return ret_val;
}

static size_t _ThumbSensorInfo__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_robot_interfaces__msg__ThumbSensorInfo(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}


static message_type_support_callbacks_t __callbacks_ThumbSensorInfo = {
  "robot_interfaces::msg",
  "ThumbSensorInfo",
  _ThumbSensorInfo__cdr_serialize,
  _ThumbSensorInfo__cdr_deserialize,
  _ThumbSensorInfo__get_serialized_size,
  _ThumbSensorInfo__max_serialized_size
};

static rosidl_message_type_support_t _ThumbSensorInfo__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_ThumbSensorInfo,
  get_message_typesupport_handle_function,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, robot_interfaces, msg, ThumbSensorInfo)() {
  return &_ThumbSensorInfo__type_support;
}

#if defined(__cplusplus)
}
#endif
