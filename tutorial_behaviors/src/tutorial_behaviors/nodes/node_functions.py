#!/usr/bin/env python3

import rospy 
import sys
from ros_bt_py_msgs.srv import AddNode, AddNodeAtIndex, LoadTreeFromPath
from ros_bt_py_msgs.srv import RemoveNode, ControlTreeExecution
from ros_bt_py_msgs.msg import Node, NodeData

string_type = "{\"py/type\": \"__builtin__.str\"}"
bool_type = "{\"py/type\": \"__builtin__.bool\"}"
int_type = "{\"py/type\": \"__builtin__.int\"}"
float_type = "{\"py/type\": \"__builtin__.float\"}"


def add_node(parent_name, node, namespace):

    if namespace == 'dual':
        service_name = '/tree_node_dual/add_node'
    elif namespace == 'triple':
        service_name = '/tree_node_triple/add_node'
    else:
        service_name = '/tree_node/add_node'        
        
    rospy.wait_for_service(service_name)

    try:
        allow_rename = True
        client = rospy.ServiceProxy(service_name, AddNode)
        response = client(parent_name, node, allow_rename)
        print(response)
        
    except rospy.ServiceException as e:
        rospy.logwarn("Service Failed: " + str(e))  


def add_node_at_index(parent_name, node, index, namespace):

    if namespace == 'dual':
        service_name = '/tree_node_dual/add_node_at_index'
    else:
        service_name = '/tree_node/add_node_at_index'
    
    rospy.wait_for_service(service_name)
    
    try:
        allow_rename = True
        client = rospy.ServiceProxy(service_name, AddNodeAtIndex)
        response = client(parent_name, node, allow_rename, new_child_index=index)
        print(response)
        
    except rospy.ServiceException as e:
        rospy.logwarn("Service Failed: " + str(e))         

def create_node(node_class, node_module, node_version, max_children, node_name, node_state, options, inputs, outputs):
    node = Node()
    node.node_class = node_class 
    node.module = node_module
    node.version = node_version
    node.max_children = max_children
    node.name = node_name
    node.state = node_state
 
    
    if options:
        node.options = options
 
    if inputs:
        node.inputs = inputs
        
    if outputs:
        node.outputs = outputs
    
    return node


def add_sequence_node(parent_name, node_name, max_children, node_state, namespace):
    node_class = 'Sequence'
    node_module = 'ros_bt_py.nodes.sequence'
    node_version = '0.9.0'
    node = create_node(node_class, node_module, node_version, max_children, node_name, node_state, options=None, inputs=None, outputs=None)
    add_node(parent_name, node, namespace)

def add_fallback_node(parent_name, node_name, max_children, node_state, namespace):
    node_class = 'Fallback'
    node_module = 'ros_bt_py.nodes.fallback'
    node_version = '0.9.0'
    node = create_node(node_class, node_module, node_version, max_children, node_name, node_state, options=None, inputs=None, outputs=None)
    add_node(parent_name, node, namespace)

def add_parallel_node(parent_name, node_name, max_children, node_state, needed_successes, namespace):
    node_class = 'Parallel'
    node_module = 'ros_bt_py.nodes.parallel'
    node_version= '0.9.0'
    
    optionsList = []
    optionMsg = NodeData()
    optionMsg.key = "needed_successes"
    optionMsg.serialized_type = int_type
    # optionMsg.serialized_value = f"\"{needed_successes}\""
    optionMsg.serialized_value = str(needed_successes)
    optionsList.append(optionMsg)
    options = optionsList
    node = create_node(node_class, node_module, node_version, max_children, node_name, node_state, options, inputs=None, outputs=None)
    add_node(parent_name, node, namespace)


def add_constant_node(parent_name, node_name, max_children, node_state, namespace, type_constant, constant_value):
    node_class = 'Constant'
    node_module = 'ros_bt_py.nodes.constant'
    node_version = '0.9.0'

    optionsList = []
    optionsMsg1 = NodeData()
    optionsMsg2 = NodeData()

    optionsMsg1.key = 'constant_type' 
    optionsMsg1.serialized_type = "{\"py/type\": \"__builtin__.type\"}"

    if type_constant == 'int':
        optionsMsg1.serialized_value = int_type
    elif type_constant == 'float':
        optionsMsg1.serialized_value = float_type
    elif type_constant == 'bool':
        optionsMsg1.serialized_value = bool_type
    else:
        optionsMsg1.serialized_value = string_type

    optionsMsg2.key = 'constant_value'

    if type_constant == 'int':
        optionsMsg2.serialized_type = int_type
    elif type_constant == 'float':
        optionsMsg2.serialized_type = float_type
    elif type_constant == 'bool':
        optionsMsg2.serialized_type = bool_type
    else:
        optionsMsg2.serialized_type = string_type
    
    if type_constant == 'int':
        optionsMsg2.serialized_value = str(constant_value)
    elif type_constant == 'float':
        optionsMsg2.serialized_value = str(constant_value)
    elif type_constant == 'bool':
        optionsMsg2.serialized_value = str(constant_value)
    else:
        optionsMsg2.serialized_value = f"\"{constant_value}\""
    
    
    optionsList.append(optionsMsg1)
    optionsList.append(optionsMsg2)
    options = optionsList 

    outputsList = []
    outputMsg1 = NodeData()
    outputMsg1.key = "constant"
    outputMsg1.serialized_value = "null"

    if type_constant == 'int':
        outputMsg1.serialized_type = int_type
    elif type_constant == 'float':
        outputMsg1.serialized_type = float_type
    elif type_constant == 'bool':
        outputMsg1.serialized_type = bool_type
    else:
        outputMsg1.serialized_type = string_type
    
    outputsList.append(outputMsg1)
    outputs = outputsList
    node = create_node(node_class, node_module, node_version, max_children, node_name, node_state, options=options, inputs=None, outputs=outputs)
    add_node(parent_name, node, namespace)


def remove_node(node_name, namespace, remove_children): 

    if namespace == 'dual':
        service_name = '/tree_node_dual/remove_node'
    else:
        service_name = '/tree_node/remove_node'

    rospy.wait_for_service(service_name)

    try:

        client = rospy.ServiceProxy(service_name, RemoveNode)
        response = client(node_name, remove_children)
        print(response)
        
    
    except rospy.ServiceException as e:
        rospy.logwarn("Service Failed: " + str(e)) 


def add_subtree(parent_name, subtree_node_name, subtree_name, node_state, namespace):
    """
    Adds a subtree to the behavior tree using the given path.

    :parent_name: The name of the parent node in the behavior tree where the subtree will be attached.
    :subtree_node_name: The name of the subtree node to be added.
    :subtree_path: The path to the saved subtree YAML file. This can be a 'file://' or 'package://' path.
    :node_state: The state of the node (e.g., NodeMsg.IDLE).
    :use_io_nodes: A boolean flag to indicate if IO nodes should be used. Defaults to False.
    """

    # Define the subtree node class, module, and version
    node_class = 'Subtree'
    node_module = 'ros_bt_py.nodes.subtree'
    node_version = '0.9.0'

    subtree_paths = {
        "Navigation": "package://tutorial_behaviors/src/tutorial_behaviors/trees/Navigation_subtree.yaml", 
        "Visual_inspection": "package://tutorial_behaviors/src/tutorial_behaviors/trees/Visual_inspection_subtree.yaml"

    }

    # Set the options with the subtree path and use_io_nodes flag
    optionsList = [] 
    option_msg1 = NodeData()
    option_msg1.key = "subtree_path"
    option_msg1.serialized_value = f"\"{subtree_paths[subtree_name]}\""
    # option_msg1.serialized_type = "{\"py/type\": \"__builtin__.str\"}"
    option_msg1.serialized_type = string_type
    optionsList.append(option_msg1)

    option_msg2 = NodeData()
    option_msg2.key = "use_io_nodes"
    option_msg2.serialized_value = "true"
    # option_msg2.serialized_type = "{\"py/type\": \"__builtin__.bool\"}"
    option_msg2.serialized_type = bool_type
    optionsList.append(option_msg2)

    options = optionsList
    # print(optionsList)

    inputs = []
    outputs = []

    # Create the subtree node
    node = create_node(
        node_class=node_class,
        node_module=node_module,
        node_version=node_version,
        max_children=0,
        node_name=subtree_node_name,
        node_state=node_state,
        options=options,
        inputs=inputs,
        outputs=outputs
    )

    # Add the subtree node to the behavior tree under the specified parent node
    add_node(parent_name, node, namespace)

def load_tree_from_path(subtree_name, namespace, permissive=True, modified_path=None):
    
    subtree_paths = {
        "Navigation": "package://tutorial_behaviors/src/tutorial_behaviors/trees/Navigation_subtree.yaml", 
        "Visual_inspection": "package://tutorial_behaviors/src/tutorial_behaviors/trees/Visual_inspection_subtree.yaml"

    }

    subtree_path = modified_path if modified_path else subtree_paths[subtree_name]

    # subtree_path = subtree_paths[subtree_name]

    if namespace == 'dual':
        service_name = '/tree_node_dual/load_tree_from_path'
    elif namespace == 'triple':
        service_name = '/tree_node_triple/load_tree_from_path'
    else:
        service_name = '/tree_node/load_tree_from_path'

    rospy.wait_for_service(service_name)

    try:
        
        client = rospy.ServiceProxy(service_name, LoadTreeFromPath)
        response = client(subtree_path, permissive)
        print(response)
        
    except rospy.ServiceException as e:
        rospy.logwarn("Service Failed: " + str(e)) 



def add_condition_node(parent_name, node_name, node_state, namespace):
    
    node_class = 'ConditionNode'
    node_module = 'tutorial_behaviors.nodes.condition_node'
    node_version = '2.0.0'

    optionsList = []
    optionMsg = NodeData()
    optionMsg.key = "param_name"
    optionMsg.serialized_value = "\"true\""
    optionMsg.serialized_type = string_type
    optionsList.append(optionMsg)
    options = optionsList    

    inputs = []
    
    outputsList = []
    outputMsg = NodeData()
    outputMsg.key = "output"
    outputMsg.serialized_value = "\"true\""
    outputMsg.serialized_type = string_type
    outputsList.append(outputMsg)
    outputs = outputsList

    node = create_node(
        node_class=node_class,
        node_module=node_module,
        node_version=node_version,
        max_children=0,
        node_name=node_name,
        node_state=node_state,
        options=options,
        inputs=inputs,
        outputs=outputs
    )

    add_node(parent_name, node, namespace)

def add_inverter_node(parent_name, node_name, node_state, namespace):
    node_class = 'Inverter'
    node_module = 'ros_bt_py.nodes.decorators'
    node_version = '0.9.0'
    max_children = 1

    node = create_node(node_class, node_module, node_version, max_children, node_name, node_state, options=None, inputs=None, outputs=None)
    add_node(parent_name, node, namespace)



def tick_tree(command, tick_frequency, namespace):

    """
    Command variable is an integer. The integer value decides how the tree will be ticked 
    
    uint8 DO_NOTHING = 0
    uint8 TICK_ONCE = 1
    uint8 TICK_PERIODICALLY = 2
    uint8 TICK_UNTIL_RESULT = 3
    uint8 STOP = 4
    uint8 RESET = 5
    uint8 SHUTDOWN = 6
    uint8 SETUP_AND_SHUTDOWN = 7

    tick frequency is a float 
    """
    
    if namespace == 'dual':
        service_name = '/tree_node_dual/control_tree_execution'
    else:
        service_name = '/tree_node/control_tree_execution'

    rospy.wait_for_service(service_name)

    try:
        client = rospy.ServiceProxy(service_name, ControlTreeExecution)
        response = client(command, tick_frequency)
        print(response)

    except rospy.ServiceException as e:
        rospy.logwarn("Service Failed: " + str(e)) 



def add_plan_goal_node(parent_name, node_name, node_state, namespace):

    node_class = 'PlanGoal'
    node_module = 'tutorial_behaviors.nodes.plan_goal'
    node_version = '2.0.0' 

    options = []
    inputs = []
    outputs = []
    # outputsList = []
    # outputMsg = NodeData()
    # outputMsg.key = "output"
    # outputMsg.serialized_value = "\"true\""
    # outputMsg.serialized_type = string_type
    # outputsList.append(outputMsg)
    # outputs = outputsList

    node = create_node(
        node_class=node_class,
        node_module=node_module,
        node_version=node_version,
        max_children=0,
        node_name=node_name,
        node_state=node_state,
        options=options,
        inputs=inputs,
        outputs=outputs
    )

    add_node(parent_name, node, namespace)


def add_move_to_goal_node(parent_name, node_name, node_state, namespace):

    node_class = 'PlanGoal'
    node_module = 'tutorial_behaviors.nodes.move_to_goal'
    node_version = '2.0.0' 

    options = []
    inputs = []
    outputs = []

    node = create_node(
        node_class=node_class,
        node_module=node_module,
        node_version=node_version,
        max_children=0,
        node_name=node_name,
        node_state=node_state,
        options=options,
        inputs=inputs,
        outputs=outputs
    )

    add_node(parent_name, node, namespace)









