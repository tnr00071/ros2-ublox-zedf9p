import os

import ament_index_python.packages
import launch
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
import launch_ros.actions


def generate_launch_description():
    config_directory = os.path.join(
        ament_index_python.packages.get_package_share_directory('ublox_gps'),
        'config')
    default_params = os.path.join(config_directory, 'zed_f9p.yaml')

    params_file_arg = DeclareLaunchArgument(
        'params_file', default_value=default_params,
        description='Path to the node parameters YAML file')
    device_arg = DeclareLaunchArgument(
        'device', default_value='/dev/ttyACM0',
        description='Serial port of the receiver (e.g. /dev/ttyACM0 on Linux, '
                    '/dev/cu.usbmodemXXXX on macOS) or tcp://host:port')

    ublox_gps_node = launch_ros.actions.Node(
        package='ublox_gps',
        executable='ublox_gps_node',
        output='both',
        parameters=[LaunchConfiguration('params_file'),
                    {'device': LaunchConfiguration('device')}])

    return launch.LaunchDescription([
        params_file_arg,
        device_arg,
        ublox_gps_node,
        launch.actions.RegisterEventHandler(
            event_handler=launch.event_handlers.OnProcessExit(
                target_action=ublox_gps_node,
                on_exit=[launch.actions.EmitEvent(
                    event=launch.events.Shutdown())],
            )),
    ])
