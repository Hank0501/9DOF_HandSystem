from setuptools import find_packages, setup

package_name = "robot_hand"

setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="n96134653",
    maintainer_email="n96134653@todo.todo",
    description="TODO: Package description",
    license="Apache-2.0",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "hand_control  = robot_hand.hand_ctrl_node:main",
            # "thumb_sensor = robot_hand.thumb_sensor_node:main",
            "sensor = robot_hand.sensor_node:main",
            "tf2_listener = robot_hand.tf2_frame_listener:main",
        ],
    },
)
