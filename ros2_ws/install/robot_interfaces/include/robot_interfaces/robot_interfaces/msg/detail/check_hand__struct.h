// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from robot_interfaces:msg/CheckHand.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__MSG__DETAIL__CHECK_HAND__STRUCT_H_
#define ROBOT_INTERFACES__MSG__DETAIL__CHECK_HAND__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Constant 'NONE'.
/**
  * 每個task都傳
 */
enum
{
  robot_interfaces__msg__CheckHand__NONE = 0
};

/// Constant 'RUNNING'.
enum
{
  robot_interfaces__msg__CheckHand__RUNNING = 1
};

/// Constant 'DONE'.
enum
{
  robot_interfaces__msg__CheckHand__DONE = 2
};

/// Constant 'FAILED'.
enum
{
  robot_interfaces__msg__CheckHand__FAILED = 3
};

/// Constant 'CANCELLED'.
enum
{
  robot_interfaces__msg__CheckHand__CANCELLED = 4
};

/// Constant 'UNKNOWN'.
enum
{
  robot_interfaces__msg__CheckHand__UNKNOWN = 5
};

/// Struct defined in msg/CheckHand in the package robot_interfaces.
typedef struct robot_interfaces__msg__CheckHand
{
  /// true: 連線正常 false: 斷線
  bool is_online;
  uint8_t reaching;
  uint8_t grasping;
  uint8_t gesture;
} robot_interfaces__msg__CheckHand;

// Struct for a sequence of robot_interfaces__msg__CheckHand.
typedef struct robot_interfaces__msg__CheckHand__Sequence
{
  robot_interfaces__msg__CheckHand * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__msg__CheckHand__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // ROBOT_INTERFACES__MSG__DETAIL__CHECK_HAND__STRUCT_H_
