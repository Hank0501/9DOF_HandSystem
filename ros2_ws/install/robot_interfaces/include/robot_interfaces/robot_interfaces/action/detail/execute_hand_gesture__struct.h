// NOLINT: This file starts with a BOM since it contain non-ASCII characters
// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from robot_interfaces:action/ExecuteHandGesture.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__ACTION__DETAIL__EXECUTE_HAND_GESTURE__STRUCT_H_
#define ROBOT_INTERFACES__ACTION__DETAIL__EXECUTE_HAND_GESTURE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'target_pose_name'
#include "rosidl_runtime_c/string.h"

/// Struct defined in action/ExecuteHandGesture in the package robot_interfaces.
typedef struct robot_interfaces__action__ExecuteHandGesture_Goal
{
  /// "HOME", "FULLY_OPEN", "PRE_GRASP"?, "RELEASE"
  rosidl_runtime_c__String target_pose_name;
} robot_interfaces__action__ExecuteHandGesture_Goal;

// Struct for a sequence of robot_interfaces__action__ExecuteHandGesture_Goal.
typedef struct robot_interfaces__action__ExecuteHandGesture_Goal__Sequence
{
  robot_interfaces__action__ExecuteHandGesture_Goal * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__action__ExecuteHandGesture_Goal__Sequence;


// Constants defined in the message

/// Constant 'SUCCESS'.
enum
{
  robot_interfaces__action__ExecuteHandGesture_Result__SUCCESS = 0
};

/// Constant 'STALLED'.
enum
{
  robot_interfaces__action__ExecuteHandGesture_Result__STALLED = 1
};

/// Constant 'COMMAND_REJECTED'.
/**
  * 目前狀態無法做此動作?
 */
enum
{
  robot_interfaces__action__ExecuteHandGesture_Result__COMMAND_REJECTED = 2
};

/// Constant 'CANCELLED'.
enum
{
  robot_interfaces__action__ExecuteHandGesture_Result__CANCELLED = 3
};

/// Constant 'UNKNOWN'.
enum
{
  robot_interfaces__action__ExecuteHandGesture_Result__UNKNOWN = 4
};

/// Struct defined in action/ExecuteHandGesture in the package robot_interfaces.
typedef struct robot_interfaces__action__ExecuteHandGesture_Result
{
  uint8_t error_code;
} robot_interfaces__action__ExecuteHandGesture_Result;

// Struct for a sequence of robot_interfaces__action__ExecuteHandGesture_Result.
typedef struct robot_interfaces__action__ExecuteHandGesture_Result__Sequence
{
  robot_interfaces__action__ExecuteHandGesture_Result * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__action__ExecuteHandGesture_Result__Sequence;


// Constants defined in the message

/// Struct defined in action/ExecuteHandGesture in the package robot_interfaces.
typedef struct robot_interfaces__action__ExecuteHandGesture_Feedback
{
  uint8_t structure_needs_at_least_one_member;
} robot_interfaces__action__ExecuteHandGesture_Feedback;

// Struct for a sequence of robot_interfaces__action__ExecuteHandGesture_Feedback.
typedef struct robot_interfaces__action__ExecuteHandGesture_Feedback__Sequence
{
  robot_interfaces__action__ExecuteHandGesture_Feedback * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__action__ExecuteHandGesture_Feedback__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'goal'
#include "robot_interfaces/action/detail/execute_hand_gesture__struct.h"

/// Struct defined in action/ExecuteHandGesture in the package robot_interfaces.
typedef struct robot_interfaces__action__ExecuteHandGesture_SendGoal_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
  robot_interfaces__action__ExecuteHandGesture_Goal goal;
} robot_interfaces__action__ExecuteHandGesture_SendGoal_Request;

// Struct for a sequence of robot_interfaces__action__ExecuteHandGesture_SendGoal_Request.
typedef struct robot_interfaces__action__ExecuteHandGesture_SendGoal_Request__Sequence
{
  robot_interfaces__action__ExecuteHandGesture_SendGoal_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__action__ExecuteHandGesture_SendGoal_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__struct.h"

/// Struct defined in action/ExecuteHandGesture in the package robot_interfaces.
typedef struct robot_interfaces__action__ExecuteHandGesture_SendGoal_Response
{
  bool accepted;
  builtin_interfaces__msg__Time stamp;
} robot_interfaces__action__ExecuteHandGesture_SendGoal_Response;

// Struct for a sequence of robot_interfaces__action__ExecuteHandGesture_SendGoal_Response.
typedef struct robot_interfaces__action__ExecuteHandGesture_SendGoal_Response__Sequence
{
  robot_interfaces__action__ExecuteHandGesture_SendGoal_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__action__ExecuteHandGesture_SendGoal_Response__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"

/// Struct defined in action/ExecuteHandGesture in the package robot_interfaces.
typedef struct robot_interfaces__action__ExecuteHandGesture_GetResult_Request
{
  unique_identifier_msgs__msg__UUID goal_id;
} robot_interfaces__action__ExecuteHandGesture_GetResult_Request;

// Struct for a sequence of robot_interfaces__action__ExecuteHandGesture_GetResult_Request.
typedef struct robot_interfaces__action__ExecuteHandGesture_GetResult_Request__Sequence
{
  robot_interfaces__action__ExecuteHandGesture_GetResult_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__action__ExecuteHandGesture_GetResult_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'result'
// already included above
// #include "robot_interfaces/action/detail/execute_hand_gesture__struct.h"

/// Struct defined in action/ExecuteHandGesture in the package robot_interfaces.
typedef struct robot_interfaces__action__ExecuteHandGesture_GetResult_Response
{
  int8_t status;
  robot_interfaces__action__ExecuteHandGesture_Result result;
} robot_interfaces__action__ExecuteHandGesture_GetResult_Response;

// Struct for a sequence of robot_interfaces__action__ExecuteHandGesture_GetResult_Response.
typedef struct robot_interfaces__action__ExecuteHandGesture_GetResult_Response__Sequence
{
  robot_interfaces__action__ExecuteHandGesture_GetResult_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__action__ExecuteHandGesture_GetResult_Response__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.h"
// Member 'feedback'
// already included above
// #include "robot_interfaces/action/detail/execute_hand_gesture__struct.h"

/// Struct defined in action/ExecuteHandGesture in the package robot_interfaces.
typedef struct robot_interfaces__action__ExecuteHandGesture_FeedbackMessage
{
  unique_identifier_msgs__msg__UUID goal_id;
  robot_interfaces__action__ExecuteHandGesture_Feedback feedback;
} robot_interfaces__action__ExecuteHandGesture_FeedbackMessage;

// Struct for a sequence of robot_interfaces__action__ExecuteHandGesture_FeedbackMessage.
typedef struct robot_interfaces__action__ExecuteHandGesture_FeedbackMessage__Sequence
{
  robot_interfaces__action__ExecuteHandGesture_FeedbackMessage * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} robot_interfaces__action__ExecuteHandGesture_FeedbackMessage__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // ROBOT_INTERFACES__ACTION__DETAIL__EXECUTE_HAND_GESTURE__STRUCT_H_
