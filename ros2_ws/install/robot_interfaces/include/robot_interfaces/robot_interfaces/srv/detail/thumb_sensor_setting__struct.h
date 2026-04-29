// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from robot_interfaces:srv/ThumbSensorSetting.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__SRV__DETAIL__THUMB_SENSOR_SETTING__STRUCT_H_
#define ROBOT_INTERFACES__SRV__DETAIL__THUMB_SENSOR_SETTING__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Constant 'IDLE'.
/**
  * 閒置
 */
enum
{
  robot_interfaces__srv__ThumbSensorSetting_Request__IDLE = 0
};

/// Constant 'MARKER_ONLY'.
/**
  * 棋盤
 */
enum
{
  robot_interfaces__srv__ThumbSensorSetting_Request__MARKER_ONLY = 2
};

/// Constant 'TRANSPARNET_ONLY'.
/**
  * 透明影像
 */
enum
{
  robot_interfaces__srv__ThumbSensorSetting_Request__TRANSPARNET_ONLY = 3
};

/// Constant 'FUSION'.
/**
  * 切換
 */
enum
{
  robot_interfaces__srv__ThumbSensorSetting_Request__FUSION = 4
};

/// Struct defined in srv/ThumbSensorSetting in the package robot_interfaces.
typedef struct robot_interfaces__srv__ThumbSensorSetting_Request
{
  uint8_t sensor_mode;
} robot_interfaces__srv__ThumbSensorSetting_Request;

// Struct for a sequence of robot_interfaces__srv__ThumbSensorSetting_Request.
typedef struct robot_interfaces__srv__ThumbSensorSetting_Request__Sequence
{
  robot_interfaces__srv__ThumbSensorSetting_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__srv__ThumbSensorSetting_Request__Sequence;


// Constants defined in the message

/// Struct defined in srv/ThumbSensorSetting in the package robot_interfaces.
typedef struct robot_interfaces__srv__ThumbSensorSetting_Response
{
  bool success;
} robot_interfaces__srv__ThumbSensorSetting_Response;

// Struct for a sequence of robot_interfaces__srv__ThumbSensorSetting_Response.
typedef struct robot_interfaces__srv__ThumbSensorSetting_Response__Sequence
{
  robot_interfaces__srv__ThumbSensorSetting_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__srv__ThumbSensorSetting_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // ROBOT_INTERFACES__SRV__DETAIL__THUMB_SENSOR_SETTING__STRUCT_H_
