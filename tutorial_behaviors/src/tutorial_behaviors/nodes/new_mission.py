import rospy 
from std_msgs.msg import String
import json
from node_functions import *
from yaml_parser import modify_yaml

def execute_task(task_name, robot_id, namespace):
    """
    Load and execute a task's behavior tree for the specified robot.
    """
    task_files = {
        "Navigation": "package://tutorial_behaviors/src/tutorial_behaviors/trees/Navigation_subtree.yaml",
        "Visual inspection": "package://tutorial_behaviors/src/tutorial_behaviors/trees/Visual_inspection_subtree.yaml"
    }

    if task_name not in task_files:
        rospy.logwarn(f"Task '{task_name}' not recognized. Skipping...")
        return

    file_path = task_files[task_name]
    rospy.loginfo(f"Loading {task_name} subtree for Robot {robot_id}")

    modified_yaml = modify_yaml(file_path, robot_id=robot_id)
    modified_yaml = f"file://{modified_yaml}" if not modified_yaml.startswith("package://") else modified_yaml
    rospy.loginfo(f"Modified YAML path: {modified_yaml}")

    load_tree_from_path(subtree_name=task_name, namespace=namespace, permissive=True, modified_path=modified_yaml)
    
    # Start execution of the tree (uncomment in actual use)
    # tick_tree(command=3, tick_frequency=5, namespace=namespace)

    # Wait for completion (Modify this based on your behavior tree framework)
    rospy.sleep(5)  # Simulated wait time. Replace with an actual completion check.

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

    # Execute Robot 1 tasks sequentially
    for task in robot1_tasks:
        execute_task(task, robot_id=1, namespace='')

    # Execute Robot 2 tasks sequentially
    for task in robot2_tasks:
        execute_task(task, robot_id=2, namespace='dual')

def mission_listener():
    rospy.init_node('mission_listener', anonymous=True)
    rospy.Subscriber("/mission_data", String, mission_callback)
    rospy.spin()

if __name__ == '__main__':
    mission_listener()