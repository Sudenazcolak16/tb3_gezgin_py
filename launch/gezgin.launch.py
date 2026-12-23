import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    default_params = os.path.join(
        get_package_share_directory('tb3_gezgin_py'),
        'config',
        'waypoints.yaml',
    )

    params_arg = DeclareLaunchArgument(
        'params_file',
        default_value=default_params,
        description='5 nokta koordinatlarini iceren YAML dosyasi',
    )

    gezgin_node = Node(
        package='tb3_gezgin_py',
        executable='gezgin_node',
        name='gezgin_node',
        output='screen',
        parameters=[{'params_file': LaunchConfiguration('params_file')}],
    )

    return LaunchDescription([params_arg, gezgin_node])
