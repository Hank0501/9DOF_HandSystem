# generated from rosidl_generator_py/resource/_idl.py.em
# with input from robot_interfaces:msg/ThumbSensorInfo.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_ThumbSensorInfo(type):
    """Metaclass of message 'ThumbSensorInfo'."""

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
                'robot_interfaces.msg.ThumbSensorInfo')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__thumb_sensor_info
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__thumb_sensor_info
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__thumb_sensor_info
            cls._TYPE_SUPPORT = module.type_support_msg__msg__thumb_sensor_info
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__thumb_sensor_info

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class ThumbSensorInfo(metaclass=Metaclass_ThumbSensorInfo):
    """Message class 'ThumbSensorInfo'."""

    __slots__ = [
        '_wrench_basis',
        '_tf_sensc_x',
        '_tf_sensc_y',
        '_tf_sensc_z',
        '_tf_sensc_roll',
        '_tf_sensc_pitch',
        '_tf_sensc_yaw',
        '_tf_bc_x',
        '_tf_bc_y',
        '_tf_bc_z',
        '_tf_bc_roll',
        '_tf_bc_pitch',
        '_tf_bc_yaw',
    ]

    _fields_and_field_types = {
        'wrench_basis': 'boolean[6]',
        'tf_sensc_x': 'double',
        'tf_sensc_y': 'double',
        'tf_sensc_z': 'double',
        'tf_sensc_roll': 'double',
        'tf_sensc_pitch': 'double',
        'tf_sensc_yaw': 'double',
        'tf_bc_x': 'double',
        'tf_bc_y': 'double',
        'tf_bc_z': 'double',
        'tf_bc_roll': 'double',
        'tf_bc_pitch': 'double',
        'tf_bc_yaw': 'double',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.Array(rosidl_parser.definition.BasicType('boolean'), 6),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.wrench_basis = kwargs.get(
            'wrench_basis',
            [bool() for x in range(6)]
        )
        self.tf_sensc_x = kwargs.get('tf_sensc_x', float())
        self.tf_sensc_y = kwargs.get('tf_sensc_y', float())
        self.tf_sensc_z = kwargs.get('tf_sensc_z', float())
        self.tf_sensc_roll = kwargs.get('tf_sensc_roll', float())
        self.tf_sensc_pitch = kwargs.get('tf_sensc_pitch', float())
        self.tf_sensc_yaw = kwargs.get('tf_sensc_yaw', float())
        self.tf_bc_x = kwargs.get('tf_bc_x', float())
        self.tf_bc_y = kwargs.get('tf_bc_y', float())
        self.tf_bc_z = kwargs.get('tf_bc_z', float())
        self.tf_bc_roll = kwargs.get('tf_bc_roll', float())
        self.tf_bc_pitch = kwargs.get('tf_bc_pitch', float())
        self.tf_bc_yaw = kwargs.get('tf_bc_yaw', float())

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
        if self.wrench_basis != other.wrench_basis:
            return False
        if self.tf_sensc_x != other.tf_sensc_x:
            return False
        if self.tf_sensc_y != other.tf_sensc_y:
            return False
        if self.tf_sensc_z != other.tf_sensc_z:
            return False
        if self.tf_sensc_roll != other.tf_sensc_roll:
            return False
        if self.tf_sensc_pitch != other.tf_sensc_pitch:
            return False
        if self.tf_sensc_yaw != other.tf_sensc_yaw:
            return False
        if self.tf_bc_x != other.tf_bc_x:
            return False
        if self.tf_bc_y != other.tf_bc_y:
            return False
        if self.tf_bc_z != other.tf_bc_z:
            return False
        if self.tf_bc_roll != other.tf_bc_roll:
            return False
        if self.tf_bc_pitch != other.tf_bc_pitch:
            return False
        if self.tf_bc_yaw != other.tf_bc_yaw:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def wrench_basis(self):
        """Message field 'wrench_basis'."""
        return self._wrench_basis

    @wrench_basis.setter
    def wrench_basis(self, value):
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
                "The 'wrench_basis' field must be a set or sequence with length 6 and each value of type 'bool'"
        self._wrench_basis = value

    @builtins.property
    def tf_sensc_x(self):
        """Message field 'tf_sensc_x'."""
        return self._tf_sensc_x

    @tf_sensc_x.setter
    def tf_sensc_x(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'tf_sensc_x' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'tf_sensc_x' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._tf_sensc_x = value

    @builtins.property
    def tf_sensc_y(self):
        """Message field 'tf_sensc_y'."""
        return self._tf_sensc_y

    @tf_sensc_y.setter
    def tf_sensc_y(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'tf_sensc_y' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'tf_sensc_y' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._tf_sensc_y = value

    @builtins.property
    def tf_sensc_z(self):
        """Message field 'tf_sensc_z'."""
        return self._tf_sensc_z

    @tf_sensc_z.setter
    def tf_sensc_z(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'tf_sensc_z' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'tf_sensc_z' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._tf_sensc_z = value

    @builtins.property
    def tf_sensc_roll(self):
        """Message field 'tf_sensc_roll'."""
        return self._tf_sensc_roll

    @tf_sensc_roll.setter
    def tf_sensc_roll(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'tf_sensc_roll' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'tf_sensc_roll' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._tf_sensc_roll = value

    @builtins.property
    def tf_sensc_pitch(self):
        """Message field 'tf_sensc_pitch'."""
        return self._tf_sensc_pitch

    @tf_sensc_pitch.setter
    def tf_sensc_pitch(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'tf_sensc_pitch' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'tf_sensc_pitch' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._tf_sensc_pitch = value

    @builtins.property
    def tf_sensc_yaw(self):
        """Message field 'tf_sensc_yaw'."""
        return self._tf_sensc_yaw

    @tf_sensc_yaw.setter
    def tf_sensc_yaw(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'tf_sensc_yaw' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'tf_sensc_yaw' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._tf_sensc_yaw = value

    @builtins.property
    def tf_bc_x(self):
        """Message field 'tf_bc_x'."""
        return self._tf_bc_x

    @tf_bc_x.setter
    def tf_bc_x(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'tf_bc_x' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'tf_bc_x' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._tf_bc_x = value

    @builtins.property
    def tf_bc_y(self):
        """Message field 'tf_bc_y'."""
        return self._tf_bc_y

    @tf_bc_y.setter
    def tf_bc_y(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'tf_bc_y' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'tf_bc_y' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._tf_bc_y = value

    @builtins.property
    def tf_bc_z(self):
        """Message field 'tf_bc_z'."""
        return self._tf_bc_z

    @tf_bc_z.setter
    def tf_bc_z(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'tf_bc_z' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'tf_bc_z' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._tf_bc_z = value

    @builtins.property
    def tf_bc_roll(self):
        """Message field 'tf_bc_roll'."""
        return self._tf_bc_roll

    @tf_bc_roll.setter
    def tf_bc_roll(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'tf_bc_roll' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'tf_bc_roll' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._tf_bc_roll = value

    @builtins.property
    def tf_bc_pitch(self):
        """Message field 'tf_bc_pitch'."""
        return self._tf_bc_pitch

    @tf_bc_pitch.setter
    def tf_bc_pitch(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'tf_bc_pitch' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'tf_bc_pitch' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._tf_bc_pitch = value

    @builtins.property
    def tf_bc_yaw(self):
        """Message field 'tf_bc_yaw'."""
        return self._tf_bc_yaw

    @tf_bc_yaw.setter
    def tf_bc_yaw(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'tf_bc_yaw' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'tf_bc_yaw' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._tf_bc_yaw = value
