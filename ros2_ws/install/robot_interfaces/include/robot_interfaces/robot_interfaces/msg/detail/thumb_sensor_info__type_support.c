// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from robot_interfaces:msg/ThumbSensorInfo.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "robot_interfaces/msg/detail/thumb_sensor_info__rosidl_typesupport_introspection_c.h"
#include "robot_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "robot_interfaces/msg/detail/thumb_sensor_info__functions.h"
#include "robot_interfaces/msg/detail/thumb_sensor_info__struct.h"


#ifdef __cplusplus
extern "C"
{
#endif

void robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__ThumbSensorInfo_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  robot_interfaces__msg__ThumbSensorInfo__init(message_memory);
}

void robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__ThumbSensorInfo_fini_function(void * message_memory)
{
  robot_interfaces__msg__ThumbSensorInfo__fini(message_memory);
}

size_t robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__size_function__ThumbSensorInfo__wrench_basis(
  const void * untyped_member)
{
  (void)untyped_member;
  return 6;
}

const void * robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__get_const_function__ThumbSensorInfo__wrench_basis(
  const void * untyped_member, size_t index)
{
  const bool * member =
    (const bool *)(untyped_member);
  return &member[index];
}

void * robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__get_function__ThumbSensorInfo__wrench_basis(
  void * untyped_member, size_t index)
{
  bool * member =
    (bool *)(untyped_member);
  return &member[index];
}

void robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__fetch_function__ThumbSensorInfo__wrench_basis(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const bool * item =
    ((const bool *)
    robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__get_const_function__ThumbSensorInfo__wrench_basis(untyped_member, index));
  bool * value =
    (bool *)(untyped_value);
  *value = *item;
}

void robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__assign_function__ThumbSensorInfo__wrench_basis(
  void * untyped_member, size_t index, const void * untyped_value)
{
  bool * item =
    ((bool *)
    robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__get_function__ThumbSensorInfo__wrench_basis(untyped_member, index));
  const bool * value =
    (const bool *)(untyped_value);
  *item = *value;
}

static rosidl_typesupport_introspection_c__MessageMember robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__ThumbSensorInfo_message_member_array[13] = {
  {
    "wrench_basis",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    6,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces__msg__ThumbSensorInfo, wrench_basis),  // bytes offset in struct
    NULL,  // default value
    robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__size_function__ThumbSensorInfo__wrench_basis,  // size() function pointer
    robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__get_const_function__ThumbSensorInfo__wrench_basis,  // get_const(index) function pointer
    robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__get_function__ThumbSensorInfo__wrench_basis,  // get(index) function pointer
    robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__fetch_function__ThumbSensorInfo__wrench_basis,  // fetch(index, &value) function pointer
    robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__assign_function__ThumbSensorInfo__wrench_basis,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "tf_sensc_x",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces__msg__ThumbSensorInfo, tf_sensc_x),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "tf_sensc_y",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces__msg__ThumbSensorInfo, tf_sensc_y),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "tf_sensc_z",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces__msg__ThumbSensorInfo, tf_sensc_z),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "tf_sensc_roll",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces__msg__ThumbSensorInfo, tf_sensc_roll),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "tf_sensc_pitch",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces__msg__ThumbSensorInfo, tf_sensc_pitch),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "tf_sensc_yaw",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces__msg__ThumbSensorInfo, tf_sensc_yaw),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "tf_bc_x",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces__msg__ThumbSensorInfo, tf_bc_x),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "tf_bc_y",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces__msg__ThumbSensorInfo, tf_bc_y),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "tf_bc_z",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces__msg__ThumbSensorInfo, tf_bc_z),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "tf_bc_roll",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces__msg__ThumbSensorInfo, tf_bc_roll),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "tf_bc_pitch",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces__msg__ThumbSensorInfo, tf_bc_pitch),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "tf_bc_yaw",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(robot_interfaces__msg__ThumbSensorInfo, tf_bc_yaw),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__ThumbSensorInfo_message_members = {
  "robot_interfaces__msg",  // message namespace
  "ThumbSensorInfo",  // message name
  13,  // number of fields
  sizeof(robot_interfaces__msg__ThumbSensorInfo),
  robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__ThumbSensorInfo_message_member_array,  // message members
  robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__ThumbSensorInfo_init_function,  // function to initialize message memory (memory has to be allocated)
  robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__ThumbSensorInfo_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__ThumbSensorInfo_message_type_support_handle = {
  0,
  &robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__ThumbSensorInfo_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_robot_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, robot_interfaces, msg, ThumbSensorInfo)() {
  if (!robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__ThumbSensorInfo_message_type_support_handle.typesupport_identifier) {
    robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__ThumbSensorInfo_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &robot_interfaces__msg__ThumbSensorInfo__rosidl_typesupport_introspection_c__ThumbSensorInfo_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
