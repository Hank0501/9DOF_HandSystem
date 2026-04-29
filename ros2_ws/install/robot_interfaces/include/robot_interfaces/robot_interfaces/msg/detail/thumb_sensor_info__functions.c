// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from robot_interfaces:msg/ThumbSensorInfo.idl
// generated code does not contain a copyright notice
#include "robot_interfaces/msg/detail/thumb_sensor_info__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


bool
robot_interfaces__msg__ThumbSensorInfo__init(robot_interfaces__msg__ThumbSensorInfo * msg)
{
  if (!msg) {
    return false;
  }
  // wrench_basis
  // tf_sensc_x
  // tf_sensc_y
  // tf_sensc_z
  // tf_sensc_roll
  // tf_sensc_pitch
  // tf_sensc_yaw
  // tf_bc_x
  // tf_bc_y
  // tf_bc_z
  // tf_bc_roll
  // tf_bc_pitch
  // tf_bc_yaw
  return true;
}

void
robot_interfaces__msg__ThumbSensorInfo__fini(robot_interfaces__msg__ThumbSensorInfo * msg)
{
  if (!msg) {
    return;
  }
  // wrench_basis
  // tf_sensc_x
  // tf_sensc_y
  // tf_sensc_z
  // tf_sensc_roll
  // tf_sensc_pitch
  // tf_sensc_yaw
  // tf_bc_x
  // tf_bc_y
  // tf_bc_z
  // tf_bc_roll
  // tf_bc_pitch
  // tf_bc_yaw
}

bool
robot_interfaces__msg__ThumbSensorInfo__are_equal(const robot_interfaces__msg__ThumbSensorInfo * lhs, const robot_interfaces__msg__ThumbSensorInfo * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // wrench_basis
  for (size_t i = 0; i < 6; ++i) {
    if (lhs->wrench_basis[i] != rhs->wrench_basis[i]) {
      return false;
    }
  }
  // tf_sensc_x
  if (lhs->tf_sensc_x != rhs->tf_sensc_x) {
    return false;
  }
  // tf_sensc_y
  if (lhs->tf_sensc_y != rhs->tf_sensc_y) {
    return false;
  }
  // tf_sensc_z
  if (lhs->tf_sensc_z != rhs->tf_sensc_z) {
    return false;
  }
  // tf_sensc_roll
  if (lhs->tf_sensc_roll != rhs->tf_sensc_roll) {
    return false;
  }
  // tf_sensc_pitch
  if (lhs->tf_sensc_pitch != rhs->tf_sensc_pitch) {
    return false;
  }
  // tf_sensc_yaw
  if (lhs->tf_sensc_yaw != rhs->tf_sensc_yaw) {
    return false;
  }
  // tf_bc_x
  if (lhs->tf_bc_x != rhs->tf_bc_x) {
    return false;
  }
  // tf_bc_y
  if (lhs->tf_bc_y != rhs->tf_bc_y) {
    return false;
  }
  // tf_bc_z
  if (lhs->tf_bc_z != rhs->tf_bc_z) {
    return false;
  }
  // tf_bc_roll
  if (lhs->tf_bc_roll != rhs->tf_bc_roll) {
    return false;
  }
  // tf_bc_pitch
  if (lhs->tf_bc_pitch != rhs->tf_bc_pitch) {
    return false;
  }
  // tf_bc_yaw
  if (lhs->tf_bc_yaw != rhs->tf_bc_yaw) {
    return false;
  }
  return true;
}

bool
robot_interfaces__msg__ThumbSensorInfo__copy(
  const robot_interfaces__msg__ThumbSensorInfo * input,
  robot_interfaces__msg__ThumbSensorInfo * output)
{
  if (!input || !output) {
    return false;
  }
  // wrench_basis
  for (size_t i = 0; i < 6; ++i) {
    output->wrench_basis[i] = input->wrench_basis[i];
  }
  // tf_sensc_x
  output->tf_sensc_x = input->tf_sensc_x;
  // tf_sensc_y
  output->tf_sensc_y = input->tf_sensc_y;
  // tf_sensc_z
  output->tf_sensc_z = input->tf_sensc_z;
  // tf_sensc_roll
  output->tf_sensc_roll = input->tf_sensc_roll;
  // tf_sensc_pitch
  output->tf_sensc_pitch = input->tf_sensc_pitch;
  // tf_sensc_yaw
  output->tf_sensc_yaw = input->tf_sensc_yaw;
  // tf_bc_x
  output->tf_bc_x = input->tf_bc_x;
  // tf_bc_y
  output->tf_bc_y = input->tf_bc_y;
  // tf_bc_z
  output->tf_bc_z = input->tf_bc_z;
  // tf_bc_roll
  output->tf_bc_roll = input->tf_bc_roll;
  // tf_bc_pitch
  output->tf_bc_pitch = input->tf_bc_pitch;
  // tf_bc_yaw
  output->tf_bc_yaw = input->tf_bc_yaw;
  return true;
}

robot_interfaces__msg__ThumbSensorInfo *
robot_interfaces__msg__ThumbSensorInfo__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  robot_interfaces__msg__ThumbSensorInfo * msg = (robot_interfaces__msg__ThumbSensorInfo *)allocator.allocate(sizeof(robot_interfaces__msg__ThumbSensorInfo), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(robot_interfaces__msg__ThumbSensorInfo));
  bool success = robot_interfaces__msg__ThumbSensorInfo__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
robot_interfaces__msg__ThumbSensorInfo__destroy(robot_interfaces__msg__ThumbSensorInfo * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    robot_interfaces__msg__ThumbSensorInfo__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
robot_interfaces__msg__ThumbSensorInfo__Sequence__init(robot_interfaces__msg__ThumbSensorInfo__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  robot_interfaces__msg__ThumbSensorInfo * data = NULL;

  if (size) {
    data = (robot_interfaces__msg__ThumbSensorInfo *)allocator.zero_allocate(size, sizeof(robot_interfaces__msg__ThumbSensorInfo), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = robot_interfaces__msg__ThumbSensorInfo__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        robot_interfaces__msg__ThumbSensorInfo__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
robot_interfaces__msg__ThumbSensorInfo__Sequence__fini(robot_interfaces__msg__ThumbSensorInfo__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      robot_interfaces__msg__ThumbSensorInfo__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

robot_interfaces__msg__ThumbSensorInfo__Sequence *
robot_interfaces__msg__ThumbSensorInfo__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  robot_interfaces__msg__ThumbSensorInfo__Sequence * array = (robot_interfaces__msg__ThumbSensorInfo__Sequence *)allocator.allocate(sizeof(robot_interfaces__msg__ThumbSensorInfo__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = robot_interfaces__msg__ThumbSensorInfo__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
robot_interfaces__msg__ThumbSensorInfo__Sequence__destroy(robot_interfaces__msg__ThumbSensorInfo__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    robot_interfaces__msg__ThumbSensorInfo__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
robot_interfaces__msg__ThumbSensorInfo__Sequence__are_equal(const robot_interfaces__msg__ThumbSensorInfo__Sequence * lhs, const robot_interfaces__msg__ThumbSensorInfo__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!robot_interfaces__msg__ThumbSensorInfo__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
robot_interfaces__msg__ThumbSensorInfo__Sequence__copy(
  const robot_interfaces__msg__ThumbSensorInfo__Sequence * input,
  robot_interfaces__msg__ThumbSensorInfo__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(robot_interfaces__msg__ThumbSensorInfo);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    robot_interfaces__msg__ThumbSensorInfo * data =
      (robot_interfaces__msg__ThumbSensorInfo *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!robot_interfaces__msg__ThumbSensorInfo__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          robot_interfaces__msg__ThumbSensorInfo__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!robot_interfaces__msg__ThumbSensorInfo__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
