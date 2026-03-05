import launch
import launch_ros
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():

    #获取默认的urdf的路径

    urdf_package_path=get_package_share_directory('display')#传入功能包名字

    default_urdf_path = os.path.join(urdf_package_path,'urdf','dog.urdf')#传入urdf目录下的文件名

    with open(default_urdf_path,'r') as file:

        robot_description_content=file.read()

    action_robot_state_publisher = launch_ros.actions.Node(

        package='robot_state_publisher',

        executable='robot_state_publisher',

        parameters=[{'robot_description':robot_description_content}]

    )

    action_joint_state_publisher = launch_ros.actions.Node(

        package='joint_state_publisher',

        executable='joint_state_publisher',

    )

    action_rviz_node=launch_ros.actions.Node(

        package='rviz2',

        executable='rviz2',

    )

    return launch.LaunchDescription([

        action_robot_state_publisher,

        action_joint_state_publisher,

        action_rviz_node,
    ])