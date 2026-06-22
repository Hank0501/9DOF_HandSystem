// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from robot_interfaces:msg/SensorInfo.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__MSG__DETAIL__SENSOR_INFO__TRAITS_HPP_
#define ROBOT_INTERFACES__MSG__DETAIL__SENSOR_INFO__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "robot_interfaces/msg/detail/sensor_info__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace robot_interfaces
{

namespace msg
{

inline void to_flow_style_yaml(
  const SensorInfo & msg,
  std::ostream & out)
{
  out << "{";
  // member: is_object_deteced
  {
    out << "is_object_deteced: ";
    rosidl_generator_traits::value_to_yaml(msg.is_object_deteced, out);
    out << ", ";
  }

  // member: thumb_wrench_basis
  {
    if (msg.thumb_wrench_basis.size() == 0) {
      out << "thumb_wrench_basis: []";
    } else {
      out << "thumb_wrench_basis: [";
      size_t pending_items = msg.thumb_wrench_basis.size();
      for (auto item : msg.thumb_wrench_basis) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: index_wrench_basis
  {
    if (msg.index_wrench_basis.size() == 0) {
      out << "index_wrench_basis: []";
    } else {
      out << "index_wrench_basis: [";
      size_t pending_items = msg.index_wrench_basis.size();
      for (auto item : msg.index_wrench_basis) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: middle_wrench_basis
  {
    if (msg.middle_wrench_basis.size() == 0) {
      out << "middle_wrench_basis: []";
    } else {
      out << "middle_wrench_basis: [";
      size_t pending_items = msg.middle_wrench_basis.size();
      for (auto item : msg.middle_wrench_basis) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const SensorInfo & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: is_object_deteced
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "is_object_deteced: ";
    rosidl_generator_traits::value_to_yaml(msg.is_object_deteced, out);
    out << "\n";
  }

  // member: thumb_wrench_basis
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.thumb_wrench_basis.size() == 0) {
      out << "thumb_wrench_basis: []\n";
    } else {
      out << "thumb_wrench_basis:\n";
      for (auto item : msg.thumb_wrench_basis) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: index_wrench_basis
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.index_wrench_basis.size() == 0) {
      out << "index_wrench_basis: []\n";
    } else {
      out << "index_wrench_basis:\n";
      for (auto item : msg.index_wrench_basis) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: middle_wrench_basis
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.middle_wrench_basis.size() == 0) {
      out << "middle_wrench_basis: []\n";
    } else {
      out << "middle_wrench_basis:\n";
      for (auto item : msg.middle_wrench_basis) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const SensorInfo & msg, bool use_flow_style = false)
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
  const robot_interfaces::msg::SensorInfo & msg,
  std::ostream & out, size_t indentation = 0)
{
  robot_interfaces::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use robot_interfaces::msg::to_yaml() instead")]]
inline std::string to_yaml(const robot_interfaces::msg::SensorInfo & msg)
{
  return robot_interfaces::msg::to_yaml(msg);
}

template<>
inline const char * data_type<robot_interfaces::msg::SensorInfo>()
{
  return "robot_interfaces::msg::SensorInfo";
}

template<>
inline const char * name<robot_interfaces::msg::SensorInfo>()
{
  return "robot_interfaces/msg/SensorInfo";
}

template<>
struct has_fixed_size<robot_interfaces::msg::SensorInfo>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<robot_interfaces::msg::SensorInfo>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<robot_interfaces::msg::SensorInfo>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // ROBOT_INTERFACES__MSG__DETAIL__SENSOR_INFO__TRAITS_HPP_
