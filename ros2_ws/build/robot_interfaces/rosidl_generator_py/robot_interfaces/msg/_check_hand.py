# generated from rosidl_generator_py/resource/_idl.py.em
# with input from robot_interfaces:msg/CheckHand.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_CheckHand(type):
    """Metaclass of message 'CheckHand'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
        'NONE': 0,
        'RUNNING': 1,
        'DONE': 2,
        'FAILED': 3,
        'CANCELLED': 4,
        'UNKNOWN': 5,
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
                'robot_interfaces.msg.CheckHand')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__check_hand
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__check_hand
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__check_hand
            cls._TYPE_SUPPORT = module.type_support_msg__msg__check_hand
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__check_hand

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
            'NONE': cls.__constants['NONE'],
            'RUNNING': cls.__constants['RUNNING'],
            'DONE': cls.__constants['DONE'],
            'FAILED': cls.__constants['FAILED'],
            'CANCELLED': cls.__constants['CANCELLED'],
            'UNKNOWN': cls.__constants['UNKNOWN'],
        }

    @property
    def NONE(self):
        """Message constant 'NONE'."""
        return Metaclass_CheckHand.__constants['NONE']

    @property
    def RUNNING(self):
        """Message constant 'RUNNING'."""
        return Metaclass_CheckHand.__constants['RUNNING']

    @property
    def DONE(self):
        """Message constant 'DONE'."""
        return Metaclass_CheckHand.__constants['DONE']

    @property
    def FAILED(self):
        """Message constant 'FAILED'."""
        return Metaclass_CheckHand.__constants['FAILED']

    @property
    def CANCELLED(self):
        """Message constant 'CANCELLED'."""
        return Metaclass_CheckHand.__constants['CANCELLED']

    @property
    def UNKNOWN(self):
        """Message constant 'UNKNOWN'."""
        return Metaclass_CheckHand.__constants['UNKNOWN']


class CheckHand(metaclass=Metaclass_CheckHand):
    """
    Message class 'CheckHand'.

    Constants:
      NONE
      RUNNING
      DONE
      FAILED
      CANCELLED
      UNKNOWN
    """

    __slots__ = [
        '_is_online',
        '_reaching',
        '_grasping',
        '_gesture',
    ]

    _fields_and_field_types = {
        'is_online': 'boolean',
        'reaching': 'uint8',
        'grasping': 'uint8',
        'gesture': 'uint8',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint8'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint8'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint8'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.is_online = kwargs.get('is_online', bool())
        self.reaching = kwargs.get('reaching', int())
        self.grasping = kwargs.get('grasping', int())
        self.gesture = kwargs.get('gesture', int())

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
        if self.is_online != other.is_online:
            return False
        if self.reaching != other.reaching:
            return False
        if self.grasping != other.grasping:
            return False
        if self.gesture != other.gesture:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def is_online(self):
        """Message field 'is_online'."""
        return self._is_online

    @is_online.setter
    def is_online(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'is_online' field must be of type 'bool'"
        self._is_online = value

    @builtins.property
    def reaching(self):
        """Message field 'reaching'."""
        return self._reaching

    @reaching.setter
    def reaching(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'reaching' field must be of type 'int'"
            assert value >= 0 and value < 256, \
                "The 'reaching' field must be an unsigned integer in [0, 255]"
        self._reaching = value

    @builtins.property
    def grasping(self):
        """Message field 'grasping'."""
        return self._grasping

    @grasping.setter
    def grasping(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'grasping' field must be of type 'int'"
            assert value >= 0 and value < 256, \
                "The 'grasping' field must be an unsigned integer in [0, 255]"
        self._grasping = value

    @builtins.property
    def gesture(self):
        """Message field 'gesture'."""
        return self._gesture

    @gesture.setter
    def gesture(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'gesture' field must be of type 'int'"
            assert value >= 0 and value < 256, \
                "The 'gesture' field must be an unsigned integer in [0, 255]"
        self._gesture = value
