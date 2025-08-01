#!/usr/bin/env python3

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    config_file_arg = DeclareLaunchArgument(
        'config_file',
        default_value='example_config.yaml',
        description='Name of the YAML configuration file in cfg folder'
    )
    
    dynamic_param_node = Node(
        package='dynamic_param',
        executable='dynamic_param_node',
        name='dynamic_reconfigurable_node',
        parameters=[{
            'config_file': LaunchConfiguration('config_file')
        }],
        output='screen'
    )
    
    rqt_reconfigure = Node(
        package='rqt_reconfigure',
        executable='rqt_reconfigure',
        name='rqt_reconfigure',
        output='screen'
    )
    
    return LaunchDescription([
        config_file_arg,
        dynamic_param_node,
        rqt_reconfigure
    ]) 