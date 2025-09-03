#!/usr/bin/env python3

import rospy 
from ros_bt_py_msgs.srv import AddNode
from ros_bt_py_msgs.msg import Node
from node_functions import *


if __name__ == '__main__':
  
    rospy.init_node('node_operations', anonymous=True)

    # When adding first node to the tree, give parent_name = '' , as there is no parent available
    # add_constant_node('', 'constant', 0, 'UNINITIALIZED',constant_type ='int', constant_value=5) 

    # add_sequence_node('', 'Sequence', 4, 'UNINITIALIZED')
    
    # add_subtree(parent_name='', subtree_node_name='',subtree_name= 'Navigation', node_state=Node.UNINITIALIZED, namespace='')

    # load_tree_from_path(subtree_name='Navigation', namespace='', permissive=True)
    
    # add_subtree(parent_name='Sequence', subtree_node_name='Subtree2', subtree_path='package://tutorial_behaviors/src/tutorial_behaviors/trees/Navigation_subtree.yaml', node_state=Node.UNINITIALIZED)
    
    # add_condition_node('', 'Condition1', Node.UNINITIALIZED)

    # add_plan_goal_node('', 'PlanGoal', Node.UNINITIALIZED)

    # add_sequence_node('', 'Sequence', 4, 'UNINITIALIZED', '')
    # add_sequence_node('', 'Sequence', 4, 'UNINITIALIZED', 'dual')

    # remove_node('Sequence', '', remove_children=False)

    # add_parallel_node('','Parallel', 4, 'UNINITIALIZED', needed_successes=2)

    # tick_tree(command=2, tick_frequency= 5.0, namespace= '')
    # tick_tree(command=2, tick_frequency= 5.0, namespace= 'dual')

    # add_constant_node('Sequence', 'Constant', 0 , 'UNINITIALIZED', '', 'bool' , 'false')

    # add_sequence_node('', 'Sequence', 4, 'UNINITIALIZED', 'triple')

    # add_constant_node('', 'Constant', 0 , 'UNINITIALIZED', 'triple', 'bool' , 'false')

    # add_inverter_node('', 'Inverter', 'UNINITIALIZED', '')