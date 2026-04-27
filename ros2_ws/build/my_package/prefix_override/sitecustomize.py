import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/n96134653/9dof_handsystem/ros2_ws/install/my_package'
