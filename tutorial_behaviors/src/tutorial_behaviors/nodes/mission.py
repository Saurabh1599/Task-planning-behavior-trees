import rospy 
from std_msgs.msg import String
import json
from node_functions import *
from yaml_parser import modify_yaml



def mission_callback(data):

    rospy.loginfo(f"Received mission data: {data.data}")

    try:
        mission_data = json.loads(data.data)
    except json.JSONDecodeError as e:
        rospy.logerr(f"Failed to parse JSON: {e}")
        return

    robot1_tasks = mission_data.get("robot1", [])
    robot2_tasks = mission_data.get("robot2", [])

    rospy.loginfo(f"Robot 1 tasks: {robot1_tasks}")
    rospy.loginfo(f"Robot 2 tasks: {robot2_tasks}")

    file_path = "package://tutorial_behaviors/src/tutorial_behaviors/trees/Navigation_subtree.yaml"
    file_path1 = "package://tutorial_behaviors/src/tutorial_behaviors/trees/Visual_inspection_subtree.yaml"
 
    if robot1_tasks:

        for task in robot1_tasks:
            if task=="Navigation":
                rospy.loginfo("Loading navigation subtree for robot 1")
                modified_yaml1 = modify_yaml(file_path, robot_id=1)
                modified_yaml1 = f"file://{modified_yaml1}" if not modified_yaml1.startswith("package://") else modified_yaml1
                print(modified_yaml1)
                load_tree_from_path(subtree_name='Navigation', namespace='', permissive=True, modified_path=modified_yaml1)
                # tick_tree(command=3, tick_frequency=5, namespace='')
            elif task=="Visual inspection":
                rospy.loginfo("Loading visual inspection subtree for robot 1")
                modified_yaml1 = modify_yaml(file_path1, robot_id=1)
                modified_yaml1 = f"file://{modified_yaml1}" if not modified_yaml1.startswith("package://") else modified_yaml1
                print(modified_yaml1)                
                load_tree_from_path(subtree_name='Visual_inspection', namespace='', permissive=True, modified_path=modified_yaml1)
                # tick_tree(command=3, tick_frequency=5, namespace='')       

    if robot2_tasks:

        for task in robot2_tasks:
            if task=="Navigation":
                rospy.loginfo("Loading navigation subtree for robot 2")
                modified_yaml2 = modify_yaml(file_path, robot_id=2)
                modified_yaml2 = f"file://{modified_yaml2}" if not modified_yaml2.startswith("package://") else modified_yaml2
                print(modified_yaml2)
                load_tree_from_path(subtree_name='Navigation', namespace='dual', permissive=True, modified_path=modified_yaml2)
                # tick_tree(command=3, tick_frequency=5, namespace='dual')
            elif task=="Visual inspection":
                rospy.loginfo("Loading visual inspection subtree for robot 2")
                modified_yaml2 = modify_yaml(file_path1, robot_id=2)
                modified_yaml2 = f"file://{modified_yaml2}" if not modified_yaml2.startswith("package://") else modified_yaml2
                print(modified_yaml2)                
                load_tree_from_path(subtree_name='Visual_inspection', namespace='dual', permissive=True, modified_path=modified_yaml2)
                # tick_tree(command=3, tick_frequency=5, namespace='dual')


def mission_listener():
    rospy.init_node('mission_listener', anonymous=True)
    rospy.Subscriber("/mission_data", String, mission_callback)
    rospy.spin()

if __name__=='__main__':
    mission_listener()
    