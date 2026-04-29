// generated from rosidl_generator_py/resource/_idl_support.c.em
// with input from robot_interfaces:msg/ThumbSensorInfo.idl
// generated code does not contain a copyright notice
#define NPY_NO_DEPRECATED_API NPY_1_7_API_VERSION
#include <Python.h>
#include <stdbool.h>
#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-function"
#endif
#include "numpy/ndarrayobject.h"
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif
#include "rosidl_runtime_c/visibility_control.h"
#include "robot_interfaces/msg/detail/thumb_sensor_info__struct.h"
#include "robot_interfaces/msg/detail/thumb_sensor_info__functions.h"

#include "rosidl_runtime_c/primitives_sequence.h"
#include "rosidl_runtime_c/primitives_sequence_functions.h"


ROSIDL_GENERATOR_C_EXPORT
bool robot_interfaces__msg__thumb_sensor_info__convert_from_py(PyObject * _pymsg, void * _ros_message)
{
  // check that the passed message is of the expected Python class
  {
    char full_classname_dest[56];
    {
      char * class_name = NULL;
      char * module_name = NULL;
      {
        PyObject * class_attr = PyObject_GetAttrString(_pymsg, "__class__");
        if (class_attr) {
          PyObject * name_attr = PyObject_GetAttrString(class_attr, "__name__");
          if (name_attr) {
            class_name = (char *)PyUnicode_1BYTE_DATA(name_attr);
            Py_DECREF(name_attr);
          }
          PyObject * module_attr = PyObject_GetAttrString(class_attr, "__module__");
          if (module_attr) {
            module_name = (char *)PyUnicode_1BYTE_DATA(module_attr);
            Py_DECREF(module_attr);
          }
          Py_DECREF(class_attr);
        }
      }
      if (!class_name || !module_name) {
        return false;
      }
      snprintf(full_classname_dest, sizeof(full_classname_dest), "%s.%s", module_name, class_name);
    }
    assert(strncmp("robot_interfaces.msg._thumb_sensor_info.ThumbSensorInfo", full_classname_dest, 55) == 0);
  }
  robot_interfaces__msg__ThumbSensorInfo * ros_message = _ros_message;
  {  // wrench_basis
    PyObject * field = PyObject_GetAttrString(_pymsg, "wrench_basis");
    if (!field) {
      return false;
    }
    {
      PyObject * seq_field = PySequence_Fast(field, "expected a sequence in 'wrench_basis'");
      if (!seq_field) {
        Py_DECREF(field);
        return false;
      }
      Py_ssize_t size = 6;
      bool * dest = ros_message->wrench_basis;
      for (Py_ssize_t i = 0; i < size; ++i) {
        PyObject * item = PySequence_Fast_GET_ITEM(seq_field, i);
        if (!item) {
          Py_DECREF(seq_field);
          Py_DECREF(field);
          return false;
        }
        assert(PyBool_Check(item));
        bool tmp = (item == Py_True);
        memcpy(&dest[i], &tmp, sizeof(bool));
      }
      Py_DECREF(seq_field);
    }
    Py_DECREF(field);
  }
  {  // tf_sensc_x
    PyObject * field = PyObject_GetAttrString(_pymsg, "tf_sensc_x");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->tf_sensc_x = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // tf_sensc_y
    PyObject * field = PyObject_GetAttrString(_pymsg, "tf_sensc_y");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->tf_sensc_y = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // tf_sensc_z
    PyObject * field = PyObject_GetAttrString(_pymsg, "tf_sensc_z");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->tf_sensc_z = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // tf_sensc_roll
    PyObject * field = PyObject_GetAttrString(_pymsg, "tf_sensc_roll");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->tf_sensc_roll = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // tf_sensc_pitch
    PyObject * field = PyObject_GetAttrString(_pymsg, "tf_sensc_pitch");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->tf_sensc_pitch = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // tf_sensc_yaw
    PyObject * field = PyObject_GetAttrString(_pymsg, "tf_sensc_yaw");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->tf_sensc_yaw = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // tf_bc_x
    PyObject * field = PyObject_GetAttrString(_pymsg, "tf_bc_x");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->tf_bc_x = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // tf_bc_y
    PyObject * field = PyObject_GetAttrString(_pymsg, "tf_bc_y");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->tf_bc_y = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // tf_bc_z
    PyObject * field = PyObject_GetAttrString(_pymsg, "tf_bc_z");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->tf_bc_z = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // tf_bc_roll
    PyObject * field = PyObject_GetAttrString(_pymsg, "tf_bc_roll");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->tf_bc_roll = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // tf_bc_pitch
    PyObject * field = PyObject_GetAttrString(_pymsg, "tf_bc_pitch");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->tf_bc_pitch = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // tf_bc_yaw
    PyObject * field = PyObject_GetAttrString(_pymsg, "tf_bc_yaw");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->tf_bc_yaw = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }

  return true;
}

ROSIDL_GENERATOR_C_EXPORT
PyObject * robot_interfaces__msg__thumb_sensor_info__convert_to_py(void * raw_ros_message)
{
  /* NOTE(esteve): Call constructor of ThumbSensorInfo */
  PyObject * _pymessage = NULL;
  {
    PyObject * pymessage_module = PyImport_ImportModule("robot_interfaces.msg._thumb_sensor_info");
    assert(pymessage_module);
    PyObject * pymessage_class = PyObject_GetAttrString(pymessage_module, "ThumbSensorInfo");
    assert(pymessage_class);
    Py_DECREF(pymessage_module);
    _pymessage = PyObject_CallObject(pymessage_class, NULL);
    Py_DECREF(pymessage_class);
    if (!_pymessage) {
      return NULL;
    }
  }
  robot_interfaces__msg__ThumbSensorInfo * ros_message = (robot_interfaces__msg__ThumbSensorInfo *)raw_ros_message;
  {  // wrench_basis
    PyObject * field = NULL;
    size_t size = 6;
    bool * src = ros_message->wrench_basis;
    field = PyList_New(size);
    if (!field) {
      return NULL;
    }
    for (size_t i = 0; i < size; ++i) {
      int rc = PyList_SetItem(field, i, PyBool_FromLong(src[i] ? 1 : 0));
      (void)rc;
      assert(rc == 0);
    }
    assert(PySequence_Check(field));
    {
      int rc = PyObject_SetAttrString(_pymessage, "wrench_basis", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // tf_sensc_x
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->tf_sensc_x);
    {
      int rc = PyObject_SetAttrString(_pymessage, "tf_sensc_x", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // tf_sensc_y
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->tf_sensc_y);
    {
      int rc = PyObject_SetAttrString(_pymessage, "tf_sensc_y", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // tf_sensc_z
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->tf_sensc_z);
    {
      int rc = PyObject_SetAttrString(_pymessage, "tf_sensc_z", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // tf_sensc_roll
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->tf_sensc_roll);
    {
      int rc = PyObject_SetAttrString(_pymessage, "tf_sensc_roll", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // tf_sensc_pitch
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->tf_sensc_pitch);
    {
      int rc = PyObject_SetAttrString(_pymessage, "tf_sensc_pitch", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // tf_sensc_yaw
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->tf_sensc_yaw);
    {
      int rc = PyObject_SetAttrString(_pymessage, "tf_sensc_yaw", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // tf_bc_x
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->tf_bc_x);
    {
      int rc = PyObject_SetAttrString(_pymessage, "tf_bc_x", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // tf_bc_y
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->tf_bc_y);
    {
      int rc = PyObject_SetAttrString(_pymessage, "tf_bc_y", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // tf_bc_z
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->tf_bc_z);
    {
      int rc = PyObject_SetAttrString(_pymessage, "tf_bc_z", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // tf_bc_roll
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->tf_bc_roll);
    {
      int rc = PyObject_SetAttrString(_pymessage, "tf_bc_roll", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // tf_bc_pitch
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->tf_bc_pitch);
    {
      int rc = PyObject_SetAttrString(_pymessage, "tf_bc_pitch", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // tf_bc_yaw
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->tf_bc_yaw);
    {
      int rc = PyObject_SetAttrString(_pymessage, "tf_bc_yaw", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }

  // ownership of _pymessage is transferred to the caller
  return _pymessage;
}
