// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from robot_interfaces:msg/SensorInfo.idl
// generated code does not contain a copyright notice
#include "robot_interfaces/msg/detail/sensor_info__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


bool
robot_interfaces__msg__SensorInfo__init(robot_interfaces__msg__SensorInfo * msg)
{
  if (!msg) {
    return false;
  }
  // is_object_deteced
  // thumb_wrench_basis
  // index_wrench_basis
  // middle_wrench_basis
  return true;
}

void
robot_interfaces__msg__SensorInfo__fini(robot_interfaces__msg__SensorInfo * msg)
{
  if (!msg) {
    return;
  }
  // is_object_deteced
  // thumb_wrench_basis
  // index_wrench_basis
  // middle_wrench_basis
}

bool
robot_interfaces__msg__SensorInfo__are_equal(const robot_interfaces__msg__SensorInfo * lhs, const robot_interfaces__msg__SensorInfo * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // is_object_deteced
  if (lhs->is_object_deteced != rhs->is_object_deteced) {
    return false;
  }
  // thumb_wrench_basis
  for (size_t i = 0; i < 6; ++i) {
    if (lhs->thumb_wrench_basis[i] != rhs->thumb_wrench_basis[i]) {
      return false;
    }
  }
  // index_wrench_basis
  for (size_t i = 0; i < 6; ++i) {
    if (lhs->index_wrench_basis[i] != rhs->index_wrench_basis[i]) {
      return false;
    }
  }
  // middle_wrench_basis
  for (size_t i = 0; i < 6; ++i) {
    if (lhs->middle_wrench_basis[i] != rhs->middle_wrench_basis[i]) {
      return false;
    }
  }
  return true;
}

bool
robot_interfaces__msg__SensorInfo__copy(
  const robot_interfaces__msg__SensorInfo * input,
  robot_interfaces__msg__SensorInfo * output)
{
  if (!input || !output) {
    return false;
  }
  // is_object_deteced
  output->is_object_deteced = input->is_object_deteced;
  // thumb_wrench_basis
  for (size_t i = 0; i < 6; ++i) {
    output->thumb_wrench_basis[i] = input->thumb_wrench_basis[i];
  }
  // index_wrench_basis
  for (size_t i = 0; i < 6; ++i) {
    output->index_wrench_basis[i] = input->index_wrench_basis[i];
  }
  // middle_wrench_basis
  for (size_t i = 0; i < 6; ++i) {
    output->middle_wrench_basis[i] = input->middle_wrench_basis[i];
  }
  return true;
}

robot_interfaces__msg__SensorInfo *
robot_interfaces__msg__SensorInfo__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  robot_interfaces__msg__SensorInfo * msg = (robot_interfaces__msg__SensorInfo *)allocator.allocate(sizeof(robot_interfaces__msg__SensorInfo), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(robot_interfaces__msg__SensorInfo));
  bool success = robot_interfaces__msg__SensorInfo__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
robot_interfaces__msg__SensorInfo__destroy(robot_interfaces__msg__SensorInfo * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    robot_interfaces__msg__SensorInfo__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
robot_interfaces__msg__SensorInfo__Sequence__init(robot_interfaces__msg__SensorInfo__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  robot_interfaces__msg__SensorInfo * data = NULL;

  if (size) {
    data = (robot_interfaces__msg__SensorInfo *)allocator.zero_allocate(size, sizeof(robot_interfaces__msg__SensorInfo), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = robot_interfaces__msg__SensorInfo__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        robot_interfaces__msg__SensorInfo__fini(&data[i - 1]);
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
robot_interfaces__msg__SensorInfo__Sequence__fini(robot_interfaces__msg__SensorInfo__Sequence * array)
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
      robot_interfaces__msg__SensorInfo__fini(&array->data[i]);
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

robot_interfaces__msg__SensorInfo__Sequence *
robot_interfaces__msg__SensorInfo__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  robot_interfaces__msg__SensorInfo__Sequence * array = (robot_interfaces__msg__SensorInfo__Sequence *)allocator.allocate(sizeof(robot_interfaces__msg__SensorInfo__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = robot_interfaces__msg__SensorInfo__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
robot_interfaces__msg__SensorInfo__Sequence__destroy(robot_interfaces__msg__SensorInfo__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    robot_interfaces__msg__SensorInfo__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
robot_interfaces__msg__SensorInfo__Sequence__are_equal(const robot_interfaces__msg__SensorInfo__Sequence * lhs, const robot_interfaces__msg__SensorInfo__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!robot_interfaces__msg__SensorInfo__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
robot_interfaces__msg__SensorInfo__Sequence__copy(
  const robot_interfaces__msg__SensorInfo__Sequence * input,
  robot_interfaces__msg__SensorInfo__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(robot_interfaces__msg__SensorInfo);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    robot_interfaces__msg__SensorInfo * data =
      (robot_interfaces__msg__SensorInfo *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!robot_interfaces__msg__SensorInfo__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          robot_interfaces__msg__SensorInfo__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!robot_interfaces__msg__SensorInfo__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
