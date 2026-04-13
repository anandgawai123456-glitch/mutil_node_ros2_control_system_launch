from setuptools import find_packages, setup

package_name = 'my_robot'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
                ['resource/my_robot']),
        ('share/my_robot', ['package.xml']),
        ('share/my_robot/launch', ['launch/robot_launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='anand',
    maintainer_email='anandgawai123456@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        'sensor_node = my_robot.sensor_node:main',
        'brain_node = my_robot.brain_node:main',
        'motor_node = my_robot.motor_node:main',        ],
    },
)
