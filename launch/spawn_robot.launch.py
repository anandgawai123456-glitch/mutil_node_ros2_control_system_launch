from launch import LaunchDescription
from launch_ros.actions import Node
import os

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            arguments=[
                '-entity', 'my_robot',
                '-file', os.path.join(
                    os.getenv('HOME'),
                    'ros2_ws/src/my_robot/urdf/robot.urdf'
                )
            ],
            output='screen'
        )
    ])
