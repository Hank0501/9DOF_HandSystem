// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from robot_interfaces:msg/ThumbSensorInfo.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__MSG__DETAIL__THUMB_SENSOR_INFO__STRUCT_H_
#define ROBOT_INTERFACES__MSG__DETAIL__THUMB_SENSOR_INFO__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in msg/ThumbSensorInfo in the package robot_interfaces.
typedef struct robot_interfaces__msg__ThumbSensorInfo
{
  bool wrench_basis[6];
  double tf_sensc_x;
  double tf_sensc_y;
  double tf_sensc_z;
  double tf_sensc_roll;
  double tf_sensc_pitch;
  double tf_sensc_yaw;
  double tf_bc_x;
  double tf_bc_y;
  double tf_bc_z;
  double tf_bc_roll;
  double tf_bc_pitch;
  double tf_bc_yaw;
} robot_interfaces__msg__ThumbSensorInfo;

// Struct for a sequence of robot_interfaces__msg__ThumbSensorInfo.
typedef struct robot_interfaces__msg__ThumbSensorInfo__Sequence
{
  robot_interfaces__msg__ThumbSensorInfo * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__msg__ThumbSensorInfo__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // ROBOT_INTERFACES__MSG__DETAIL__THUMB_SENSOR_INFO__STRUCT_H_
