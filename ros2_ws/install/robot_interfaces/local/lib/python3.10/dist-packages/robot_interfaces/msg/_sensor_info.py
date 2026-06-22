# generated from rosidl_generator_py/resource/_idl.py.em
# with input from robot_interfaces:msg/SensorInfo.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_SensorInfo(type):
    """Metaclass of message 'SensorInfo'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('robot_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'robot_interfaces.msg.SensorInfo')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__sensor_info
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__sensor_info
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__sensor_info
            cls._TYPE_SUPPORT = module.type_support_msg__msg__sensor_info
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__sensor_info

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class SensorInfo(metaclass=Metaclass_SensorInfo):
    """Message class 'SensorInfo'."""

    __slots__ = [
        '_is_object_deteced',
        '_thumb_wrench_basis',
        '_index_wrench_basis',
        '_middle_wrench_basis',
    ]

    _fields_and_field_types = {
        'is_object_deteced': 'boolean',
        'thumb_wrench_basis': 'boolean[6]',
        'index_wrench_basis': 'boolean[6]',
        'middle_wrench_basis': 'boolean[6]',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.Array(rosidl_parser.definition.BasicType('boolean'), 6),  # noqa: E501
        rosidl_parser.definition.Array(rosidl_parser.definition.BasicType('boolean'), 6),  # noqa: E501
        rosidl_parser.definition.Array(rosidl_parser.definition.BasicType('boolean'), 6),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.is_object_deteced = kwargs.get('is_object_deteced', bool())
        self.thumb_wrench_basis = kwargs.get(
            'thumb_wrench_basis',
            [bool() for x in range(6)]
        )
        self.index_wrench_basis = kwargs.get(
            'index_wrench_basis',
            [bool() for x in range(6)]
        )
        self.middle_wrench_basis = kwargs.get(
            'middle_wrench_basis',
            [bool() for x in range(6)]
        )

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.is_object_deteced != other.is_object_deteced:
            return False
        if self.thumb_wrench_basis != other.thumb_wrench_basis:
            return False
        if self.index_wrench_basis != other.index_wrench_basis:
            return False
        if self.middle_wrench_basis != other.middle_wrench_basis:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def is_object_deteced(self):
        """Message field 'is_object_deteced'."""
        return self._is_object_deteced

    @is_object_deteced.setter
    def is_object_deteced(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'is_object_deteced' field must be of type 'bool'"
        self._is_object_deteced = value

    @builtins.property
    def thumb_wrench_basis(self):
        """Message field 'thumb_wrench_basis'."""
        return self._thumb_wrench_basis

    @thumb_wrench_basis.setter
    def thumb_wrench_basis(self, value):
        if __debug__:
            from collections.abc import Sequence
            from collections.abc import Set
            from collections import UserList
            from collections import UserString
            assert \
                ((isinstance(value, Sequence) or
                  isinstance(value, Set) or
                  isinstance(value, UserList)) and
                 not isinstance(value, str) and
                 not isinstance(value, UserString) and
                 len(value) == 6 and
                 all(isinstance(v, bool) for v in value) and
                 True), \
                "The 'thumb_wrench_basis' field must be a set or sequence with length 6 and each value of type 'bool'"
        self._thumb_wrench_basis = value

    @builtins.property
    def index_wrench_basis(self):
        """Message field 'index_wrench_basis'."""
        return self._index_wrench_basis

    @index_wrench_basis.setter
    def index_wrench_basis(self, value):
        if __debug__:
            from collections.abc import Sequence
            from collections.abc import Set
            from collections import UserList
            from collections import UserString
            assert \
                ((isinstance(value, Sequence) or
                  isinstance(value, Set) or
                  isinstance(value, UserList)) and
                 not isinstance(value, str) and
                 not isinstance(value, UserString) and
                 len(value) == 6 and
                 all(isinstance(v, bool) for v in value) and
                 True), \
                "The 'index_wrench_basis' field must be a set or sequence with length 6 and each value of type 'bool'"
        self._index_wrench_basis = value

    @builtins.property
    def middle_wrench_basis(self):
        """Message field 'middle_wrench_basis'."""
        return self._middle_wrench_basis

    @middle_wrench_basis.setter
    def middle_wrench_basis(self, value):
        if __debug__:
            from collections.abc import Sequence
            from collections.abc import Set
            from collections import UserList
            from collections import UserString
            assert \
                ((isinstance(value, Sequence) or
                  isinstance(value, Set) or
                  isinstance(value, UserList)) and
                 not isinstance(value, str) and
                 not isinstance(value, UserString) and
                 len(value) == 6 and
                 all(isinstance(v, bool) for v in value) and
                 True), \
                "The 'middle_wrench_basis' field must be a set or sequence with length 6 and each value of type 'bool'"
        self._middle_wrench_basis = value
