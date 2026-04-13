
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    return LaunchDescription([

        Node(
            package='my_robot',
            executable='sensor_node',
            name='sensor_node',
            output='screen'
        ),

        Node(
            package='my_robot',
            executable='brain_node',
            name='brain_node',
            output='screen'
        ),

        Node(
            package='my_robot',
            executable='motor_node',
            name='motor_node',
            output='screen'
        )
    ])
