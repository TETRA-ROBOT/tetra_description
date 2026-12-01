import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import PathJoinSubstitution, Command, LaunchConfiguration
from launch_ros.substitutions import FindPackageShare
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():
    ld = LaunchDescription()

    use_sim_time_arg = DeclareLaunchArgument('use_sim_time', default_value="true", description="Use simulation clock if true")
    robot_model_arg = DeclareLaunchArgument('robot_model', default_value="m", description="TETRA robot model (m, h, edu, mh, s, sm)")

    rsp_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{
            'use_sim_time': LaunchConfiguration('use_sim_time'),
            # 문자열로 감싼다. 그대로 넘기면 launch_ros 가 URDF 를 YAML 로 읽으려 해 주석의 ': ' 에서 막혀 EDU 가 뜨지 않았다
            'robot_description': ParameterValue(Command([
                'xacro ',
                PathJoinSubstitution([
                    FindPackageShare('tetra_description'),
                    'urdf',
                    'tetra_robot.urdf.xacro',
                ]),
                ' robot_model:=',
                LaunchConfiguration('robot_model'),
                # M 후면 초음파 프레임. tetra.xacro 는 M 일 때만 들어오므로 다른 모델에는 영향이 없다
                ' m_rear_sonar:=true',
            ]), value_type=str),
        }]
    )

    ld.add_action(use_sim_time_arg)
    ld.add_action(robot_model_arg)
    ld.add_action(rsp_node)

    return ld
