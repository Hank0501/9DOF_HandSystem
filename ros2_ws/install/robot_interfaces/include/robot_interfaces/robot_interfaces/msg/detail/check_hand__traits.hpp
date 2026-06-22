// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from robot_interfaces:msg/CheckHand.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__MSG__DETAIL__CHECK_HAND__TRAITS_HPP_
#define ROBOT_INTERFACES__MSG__DETAIL__CHECK_HAND__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "robot_interfaces/msg/detail/check_hand__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace robot_interfaces
{

namespace msg
{

inline void to_flow_style_yaml(
  const CheckHand & msg,
  std::ostream & out)
{
  out << "{";
  // member: is_online
  {
    out << "is_online: ";
    rosidl_generator_traits::value_to_yaml(msg.is_online, out);
    out << ", ";
  }

  // member: reaching
  {
    out << "reaching: ";
    rosidl_generator_traits::value_to_yaml(msg.reaching, out);
    out << ", ";
  }

  // member: grasping
  {
    out << "grasping: ";
    rosidl_generator_traits::value_to_yaml(msg.grasping, out);
    out << ", ";
  }

  // member: gesture
  {
    out << "gesture: ";
    rosidl_generator_traits::value_to_yaml(msg.gesture, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const CheckHand & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: is_online
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "is_online: ";
    rosidl_generator_traits::value_to_yaml(msg.is_online, out);
    out << "\n";
  }

  // member: reaching
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "reaching: ";
    rosidl_generator_traits::value_to_yaml(msg.reaching, out);
    out << "\n";
  }

  // member: grasping
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "grasping: ";
    rosidl_generator_traits::value_to_yaml(msg.grasping, out);
    out << "\n";
  }

  // member: gesture
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "gesture: ";
    rosidl_generator_traits::value_to_yaml(msg.gesture, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const CheckHand & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace msg

}  // namespace robot_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use robot_interfaces::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const robot_interfaces::msg::CheckHand & msg,
  std::ostream & out, size_t indentation = 0)
{
  robot_interfaces::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use robot_interfaces::msg::to_yaml() instead")]]
inline std::string to_yaml(const robot_interfaces::msg::CheckHand & msg)
{
  return robot_interfaces::msg::to_yaml(msg);
}

template<>
inline const char * data_type<robot_interfaces::msg::CheckHand>()
{
  return "robot_interfaces::msg::CheckHand";
}

template<>
inline const char * name<robot_interfaces::msg::CheckHand>()
{
  return "robot_interfaces/msg/CheckHand";
}

template<>
struct has_fixed_size<robot_interfaces::msg::CheckHand>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<robot_interfaces::msg::CheckHand>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<robot_interfaces::msg::CheckHand>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // ROBOT_INTERFACES__MSG__DETAIL__CHECK_HAND__TRAITS_HPP_
