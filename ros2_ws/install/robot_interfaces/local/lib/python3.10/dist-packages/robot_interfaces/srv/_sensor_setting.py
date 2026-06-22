# generated from rosidl_generator_py/resource/_idl.py.em
# with input from robot_interfaces:srv/SensorSetting.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_SensorSetting_Request(type):
    """Metaclass of message 'SensorSetting_Request'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
        'IDLE': 0,
        'CONNECTOR_A': 1,
        'FAN': 2,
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
                'robot_interfaces.srv.SensorSetting_Request')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__sensor_setting__request
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__sensor_setting__request
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__sensor_setting__request
            cls._TYPE_SUPPORT = module.type_support_msg__srv__sensor_setting__request
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__sensor_setting__request

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
            'IDLE': cls.__constants['IDLE'],
            'CONNECTOR_A': cls.__constants['CONNECTOR_A'],
            'FAN': cls.__constants['FAN'],
        }

    @property
    def IDLE(self):
        """Message constant 'IDLE'."""
        return Metaclass_SensorSetting_Request.__constants['IDLE']

    @property
    def CONNECTOR_A(self):
        """Message constant 'CONNECTOR_A'."""
        return Metaclass_SensorSetting_Request.__constants['CONNECTOR_A']

    @property
    def FAN(self):
        """Message constant 'FAN'."""
        return Metaclass_SensorSetting_Request.__constants['FAN']


class SensorSetting_Request(metaclass=Metaclass_SensorSetting_Request):
    """
    Message class 'SensorSetting_Request'.

    Constants:
      IDLE
      CONNECTOR_A
      FAN
    """

    __slots__ = [
        '_sensor_mode',
    ]

    _fields_and_field_types = {
        'sensor_mode': 'uint8',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('uint8'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.sensor_mode = kwargs.get('sensor_mode', int())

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
        if self.sensor_mode != other.sensor_mode:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def sensor_mode(self):
        """Message field 'sensor_mode'."""
        return self._sensor_mode

    @sensor_mode.setter
    def sensor_mode(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'sensor_mode' field must be of type 'int'"
            assert value >= 0 and value < 256, \
                "The 'sensor_mode' field must be an unsigned integer in [0, 255]"
        self._sensor_mode = value


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_SensorSetting_Response(type):
    """Metaclass of message 'SensorSetting_Response'."""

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
                'robot_interfaces.srv.SensorSetting_Response')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__sensor_setting__response
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__sensor_setting__response
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__sensor_setting__response
            cls._TYPE_SUPPORT = module.type_support_msg__srv__sensor_setting__response
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__sensor_setting__response

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class SensorSetting_Response(metaclass=Metaclass_SensorSetting_Response):
    """Message class 'SensorSetting_Response'."""

    __slots__ = [
        '_success',
    ]

    _fields_and_field_types = {
        'success': 'boolean',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.success = kwargs.get('success', bool())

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
        if self.success != other.success:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def success(self):
        """Message field 'success'."""
        return self._success

    @success.setter
    def success(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'success' field must be of type 'bool'"
        self._success = value


class Metaclass_SensorSetting(type):
    """Metaclass of service 'SensorSetting'."""

    _TYPE_SUPPORT = None

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('robot_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'robot_interfaces.srv.SensorSetting')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_srv__srv__sensor_setting

            from robot_interfaces.srv import _sensor_setting
            if _sensor_setting.Metaclass_SensorSetting_Request._TYPE_SUPPORT is None:
                _sensor_setting.Metaclass_SensorSetting_Request.__import_type_support__()
            if _sensor_setting.Metaclass_SensorSetting_Response._TYPE_SUPPORT is None:
                _sensor_setting.Metaclass_SensorSetting_Response.__import_type_support__()


class SensorSetting(metaclass=Metaclass_SensorSetting):
    from robot_interfaces.srv._sensor_setting import SensorSetting_Request as Request
    from robot_interfaces.srv._sensor_setting import SensorSetting_Response as Response

    def __init__(self):
        raise NotImplementedError('Service classes can not be instantiated')
