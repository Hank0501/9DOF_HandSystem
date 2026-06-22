// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from robot_interfaces:msg/SensorInfo.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__MSG__DETAIL__SENSOR_INFO__STRUCT_H_
#define ROBOT_INTERFACES__MSG__DETAIL__SENSOR_INFO__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in msg/SensorInfo in the package robot_interfaces.
typedef struct robot_interfaces__msg__SensorInfo
{
  /// 物體是否穩定被抓著(可能由感測器判斷、可能由額外算法判斷)
  bool is_object_deteced;
  /// 全0代表沒有接觸
  bool thumb_wrench_basis[6];
  bool index_wrench_basis[6];
  bool middle_wrench_basis[6];
} robot_interfaces__msg__SensorInfo;

// Struct for a sequence of robot_interfaces__msg__SensorInfo.
typedef struct robot_interfaces__msg__SensorInfo__Sequence
{
  robot_interfaces__msg__SensorInfo * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__msg__SensorInfo__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // ROBOT_INTERFACES__MSG__DETAIL__SENSOR_INFO__STRUCT_H_
