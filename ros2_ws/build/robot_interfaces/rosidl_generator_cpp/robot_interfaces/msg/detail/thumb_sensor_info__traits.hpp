// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from robot_interfaces:msg/ThumbSensorInfo.idl
// generated code does not contain a copyright notice

#ifndef ROBOT_INTERFACES__MSG__DETAIL__THUMB_SENSOR_INFO__TRAITS_HPP_
#define ROBOT_INTERFACES__MSG__DETAIL__THUMB_SENSOR_INFO__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "robot_interfaces/msg/detail/thumb_sensor_info__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace robot_interfaces
{

namespace msg
{

inline void to_flow_style_yaml(
  const ThumbSensorInfo & msg,
  std::ostream & out)
{
  out << "{";
  // member: wrench_basis
  {
    if (msg.wrench_basis.size() == 0) {
      out << "wrench_basis: []";
    } else {
      out << "wrench_basis: [";
      size_t pending_items = msg.wrench_basis.size();
      for (auto item : msg.wrench_basis) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: tf_sensc_x
  {
    out << "tf_sensc_x: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_sensc_x, out);
    out << ", ";
  }

  // member: tf_sensc_y
  {
    out << "tf_sensc_y: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_sensc_y, out);
    out << ", ";
  }

  // member: tf_sensc_z
  {
    out << "tf_sensc_z: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_sensc_z, out);
    out << ", ";
  }

  // member: tf_sensc_roll
  {
    out << "tf_sensc_roll: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_sensc_roll, out);
    out << ", ";
  }

  // member: tf_sensc_pitch
  {
    out << "tf_sensc_pitch: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_sensc_pitch, out);
    out << ", ";
  }

  // member: tf_sensc_yaw
  {
    out << "tf_sensc_yaw: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_sensc_yaw, out);
    out << ", ";
  }

  // member: tf_bc_x
  {
    out << "tf_bc_x: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_bc_x, out);
    out << ", ";
  }

  // member: tf_bc_y
  {
    out << "tf_bc_y: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_bc_y, out);
    out << ", ";
  }

  // member: tf_bc_z
  {
    out << "tf_bc_z: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_bc_z, out);
    out << ", ";
  }

  // member: tf_bc_roll
  {
    out << "tf_bc_roll: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_bc_roll, out);
    out << ", ";
  }

  // member: tf_bc_pitch
  {
    out << "tf_bc_pitch: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_bc_pitch, out);
    out << ", ";
  }

  // member: tf_bc_yaw
  {
    out << "tf_bc_yaw: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_bc_yaw, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ThumbSensorInfo & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: wrench_basis
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.wrench_basis.size() == 0) {
      out << "wrench_basis: []\n";
    } else {
      out << "wrench_basis:\n";
      for (auto item : msg.wrench_basis) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: tf_sensc_x
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "tf_sensc_x: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_sensc_x, out);
    out << "\n";
  }

  // member: tf_sensc_y
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "tf_sensc_y: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_sensc_y, out);
    out << "\n";
  }

  // member: tf_sensc_z
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "tf_sensc_z: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_sensc_z, out);
    out << "\n";
  }

  // member: tf_sensc_roll
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "tf_sensc_roll: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_sensc_roll, out);
    out << "\n";
  }

  // member: tf_sensc_pitch
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "tf_sensc_pitch: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_sensc_pitch, out);
    out << "\n";
  }

  // member: tf_sensc_yaw
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "tf_sensc_yaw: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_sensc_yaw, out);
    out << "\n";
  }

  // member: tf_bc_x
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "tf_bc_x: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_bc_x, out);
    out << "\n";
  }

  // member: tf_bc_y
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "tf_bc_y: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_bc_y, out);
    out << "\n";
  }

  // member: tf_bc_z
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "tf_bc_z: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_bc_z, out);
    out << "\n";
  }

  // member: tf_bc_roll
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "tf_bc_roll: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_bc_roll, out);
    out << "\n";
  }

  // member: tf_bc_pitch
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "tf_bc_pitch: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_bc_pitch, out);
    out << "\n";
  }

  // member: tf_bc_yaw
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "tf_bc_yaw: ";
    rosidl_generator_traits::value_to_yaml(msg.tf_bc_yaw, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ThumbSensorInfo & msg, bool use_flow_style = false)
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
  const robot_interfaces::msg::ThumbSensorInfo & msg,
  std::ostream & out, size_t indentation = 0)
{
  robot_interfaces::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use robot_interfaces::msg::to_yaml() instead")]]
inline std::string to_yaml(const robot_interfaces::msg::ThumbSensorInfo & msg)
{
  return robot_interfaces::msg::to_yaml(msg);
}

template<>
inline const char * data_type<robot_interfaces::msg::ThumbSensorInfo>()
{
  return "robot_interfaces::msg::ThumbSensorInfo";
}

template<>
inline const char * name<robot_interfaces::msg::ThumbSensorInfo>()
{
  return "robot_interfaces/msg/ThumbSensorInfo";
}

template<>
struct has_fixed_size<robot_interfaces::msg::ThumbSensorInfo>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<robot_interfaces::msg::ThumbSensorInfo>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<robot_interfaces::msg::ThumbSensorInfo>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // ROBOT_INTERFACES__MSG__DETAIL__THUMB_SENSOR_INFO__TRAITS_HPP_
