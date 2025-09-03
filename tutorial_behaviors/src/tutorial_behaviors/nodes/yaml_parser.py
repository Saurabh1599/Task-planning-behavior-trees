import yaml 
import os 
import rospkg
import rospy

def modify_yaml(file_path, robot_id):

    if file_path.startswith("package://"):
        rospack = rospkg.RosPack()
        package_name = file_path.split("/")[2]
        relative_path = "/".join(file_path.split("/")[3:])
        package_path = rospack.get_path(package_name)
        file_path = os.path.join(package_path, relative_path)

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"YAML file not found: {file_path}")

    directory = os.path.dirname(file_path)
    # base_filename = f"Robot{robot_id}_navigation_subtree.yaml".format(robot_id)
    base_filename = f"Robot{robot_id}_" + ("navigation_subtree.yaml" if "Navigation" in file_path else "visual_inspection_subtree.yaml")

    with open(file_path, 'r') as file:
        data = yaml.safe_load(file)

    # Update param values for given robot

    for node in data.get('nodes', []):
        if node['node_class'] == "ConditionNode":
            for option in node.get('options', []):
                if option['key'] == "param_name":
                    param_name = option['serialized_value'].strip('\"')
                    if param_name in ["goal_received_status", "goal_reached_status"]:
                        new_param = f'goal{robot_id}_{param_name.split("_")[1]}_status'
                        option['serialized_value'] = f'\"\\\"{new_param}\\\"\"'
                        rospy.set_param(new_param, False)
                        # option['serialized_value'] = f'\"\\\"goal{robot_id}_{param_name.split("_")[1]}_status\\\"\"'
                    if param_name in ["camera_on_status", "object_detection_status"]:
                        new_param = f'camera{robot_id}_{param_name.split("_")[1]}_status'
                        option['serialized_value'] = f'\"\\\"{new_param}\\\"\"'
                        rospy.set_param(new_param, False)
                        # option['serialized_value'] = f'\"\\\"camera{robot_id}_{param_name.split("_")[1]}_status\\\"\"'

    os.makedirs(directory, exist_ok=True)
    
    modified_file_path = os.path.join(directory, base_filename)
    
    with open(modified_file_path, 'w') as file:
        yaml.dump(data, file, default_flow_style=False)

    
    return modified_file_path


