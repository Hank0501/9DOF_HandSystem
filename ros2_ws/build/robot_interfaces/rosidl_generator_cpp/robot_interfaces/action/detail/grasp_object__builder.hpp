// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from robot_interfaces:action/GraspObject.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__ACTION__DETAIL__GRASP_OBJECT__BUILDER_HPP_
#define ROBOT_INTERFACES__ACTION__DETAIL__GRASP_OBJECT__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "robot_interfaces/action/detail/grasp_object__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace robot_interfaces
{

namespace action
{

namespace builder
{

class Init_GraspObject_Goal_max_effort
{
public:
  explicit Init_GraspObject_Goal_max_effort(::robot_interfaces::action::GraspObject_Goal & msg)
  : msg_(msg)
  {}
  ::robot_interfaces::action::GraspObject_Goal max_effort(::robot_interfaces::action::GraspObject_Goal::_max_effort_type arg)
  {
    msg_.max_effort = std::move(arg);
    return std::move(msg_);
  }

private:
  ::robot_interfaces::action::GraspObject_Goal msg_;
};

class Init_GraspObject_Goal_command_code
{
public:
  Init_GraspObject_Goal_command_code()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_GraspObject_Goal_max_effort command_code(::robot_interfaces::action::GraspObject_Goal::_command_code_type arg)
  {
    msg_.command_code = std::move(arg);
    return Init_GraspObject_Goal_max_effort(msg_);
  }

private:
  ::robot_interfaces::action::GraspObject_Goal msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::robot_interfaces::action::GraspObject_Goal>()
{
  return robot_interfaces::action::builder::Init_GraspObject_Goal_command_code();
}

}  // namespace robot_interfaces


namespace robot_interfaces
{

namespace action
{

namespace builder
{

class Init_GraspObject_Result_error_code
{
public:
  Init_GraspObject_Result_error_code()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::robot_interfaces::action::GraspObject_Result error_code(::robot_interfaces::action::GraspObject_Result::_error_code_type arg)
  {
    msg_.error_code = std::move(arg);
    return std::move(msg_);
  }

private:
  ::robot_interfaces::action::GraspObject_Result msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::robot_interfaces::action::GraspObject_Result>()
{
  return robot_interfaces::action::builder::Init_GraspObject_Result_error_code();
}

}  // namespace robot_interfaces


namespace robot_interfaces
{

namespace action
{


}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::robot_interfaces::action::GraspObject_Feedback>()
{
  return ::robot_interfaces::action::GraspObject_Feedback(rosidl_runtime_cpp::MessageInitialization::ZERO);
}

}  // namespace robot_interfaces


namespace robot_interfaces
{

namespace action
{

namespace builder
{

class Init_GraspObject_SendGoal_Request_goal
{
public:
  explicit Init_GraspObject_SendGoal_Request_goal(::robot_interfaces::action::GraspObject_SendGoal_Request & msg)
  : msg_(msg)
  {}
  ::robot_interfaces::action::GraspObject_SendGoal_Request goal(::robot_interfaces::action::GraspObject_SendGoal_Request::_goal_type arg)
  {
    msg_.goal = std::move(arg);
    return std::move(msg_);
  }

private:
  ::robot_interfaces::action::GraspObject_SendGoal_Request msg_;
};

class Init_GraspObject_SendGoal_Request_goal_id
{
public:
  Init_GraspObject_SendGoal_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_GraspObject_SendGoal_Request_goal goal_id(::robot_interfaces::action::GraspObject_SendGoal_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_GraspObject_SendGoal_Request_goal(msg_);
  }

private:
  ::robot_interfaces::action::GraspObject_SendGoal_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::robot_interfaces::action::GraspObject_SendGoal_Request>()
{
  return robot_interfaces::action::builder::Init_GraspObject_SendGoal_Request_goal_id();
}

}  // namespace robot_interfaces


namespace robot_interfaces
{

namespace action
{

namespace builder
{

class Init_GraspObject_SendGoal_Response_stamp
{
public:
  explicit Init_GraspObject_SendGoal_Response_stamp(::robot_interfaces::action::GraspObject_SendGoal_Response & msg)
  : msg_(msg)
  {}
  ::robot_interfaces::action::GraspObject_SendGoal_Response stamp(::robot_interfaces::action::GraspObject_SendGoal_Response::_stamp_type arg)
  {
    msg_.stamp = std::move(arg);
    return std::move(msg_);
  }

private:
  ::robot_interfaces::action::GraspObject_SendGoal_Response msg_;
};

class Init_GraspObject_SendGoal_Response_accepted
{
public:
  Init_GraspObject_SendGoal_Response_accepted()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_GraspObject_SendGoal_Response_stamp accepted(::robot_interfaces::action::GraspObject_SendGoal_Response::_accepted_type arg)
  {
    msg_.accepted = std::move(arg);
    return Init_GraspObject_SendGoal_Response_stamp(msg_);
  }

private:
  ::robot_interfaces::action::GraspObject_SendGoal_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::robot_interfaces::action::GraspObject_SendGoal_Response>()
{
  return robot_interfaces::action::builder::Init_GraspObject_SendGoal_Response_accepted();
}

}  // namespace robot_interfaces


namespace robot_interfaces
{

namespace action
{

namespace builder
{

class Init_GraspObject_GetResult_Request_goal_id
{
public:
  Init_GraspObject_GetResult_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::robot_interfaces::action::GraspObject_GetResult_Request goal_id(::robot_interfaces::action::GraspObject_GetResult_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::robot_interfaces::action::GraspObject_GetResult_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::robot_interfaces::action::GraspObject_GetResult_Request>()
{
  return robot_interfaces::action::builder::Init_GraspObject_GetResult_Request_goal_id();
}

}  // namespace robot_interfaces


namespace robot_interfaces
{

namespace action
{

namespace builder
{

class Init_GraspObject_GetResult_Response_result
{
public:
  explicit Init_GraspObject_GetResult_Response_result(::robot_interfaces::action::GraspObject_GetResult_Response & msg)
  : msg_(msg)
  {}
  ::robot_interfaces::action::GraspObject_GetResult_Response result(::robot_interfaces::action::GraspObject_GetResult_Response::_result_type arg)
  {
    msg_.result = std::move(arg);
    return std::move(msg_);
  }

private:
  ::robot_interfaces::action::GraspObject_GetResult_Response msg_;
};

class Init_GraspObject_GetResult_Response_status
{
public:
  Init_GraspObject_GetResult_Response_status()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_GraspObject_GetResult_Response_result status(::robot_interfaces::action::GraspObject_GetResult_Response::_status_type arg)
  {
    msg_.status = std::move(arg);
    return Init_GraspObject_GetResult_Response_result(msg_);
  }

private:
  ::robot_interfaces::action::GraspObject_GetResult_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::robot_interfaces::action::GraspObject_GetResult_Response>()
{
  return robot_interfaces::action::builder::Init_GraspObject_GetResult_Response_status();
}

}  // namespace robot_interfaces


namespace robot_interfaces
{

namespace action
{

namespace builder
{

class Init_GraspObject_FeedbackMessage_feedback
{
public:
  explicit Init_GraspObject_FeedbackMessage_feedback(::robot_interfaces::action::GraspObject_FeedbackMessage & msg)
  : msg_(msg)
  {}
  ::robot_interfaces::action::GraspObject_FeedbackMessage feedback(::robot_interfaces::action::GraspObject_FeedbackMessage::_feedback_type arg)
  {
    msg_.feedback = std::move(arg);
    return std::move(msg_);
  }

private:
  ::robot_interfaces::action::GraspObject_FeedbackMessage msg_;
};

class Init_GraspObject_FeedbackMessage_goal_id
{
public:
  Init_GraspObject_FeedbackMessage_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_GraspObject_FeedbackMessage_feedback goal_id(::robot_interfaces::action::GraspObject_FeedbackMessage::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_GraspObject_FeedbackMessage_feedback(msg_);
  }

private:
  ::robot_interfaces::action::GraspObject_FeedbackMessage msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::robot_interfaces::action::GraspObject_FeedbackMessage>()
{
  return robot_interfaces::action::builder::Init_GraspObject_FeedbackMessage_goal_id();
}

}  // namespace robot_interfaces

#endif  // ROBOT_INTERFACES__ACTION__DETAIL__GRASP_OBJECT__BUILDER_HPP_
