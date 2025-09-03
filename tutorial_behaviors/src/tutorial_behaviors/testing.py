import rospy 
import actionlib
import yaml
import os
import move_base_msgs
from std_msgs.msg import String, Bool
from geometry_msgs.msg import PoseStamped
from ros_bt_py_msgs.msg import Node as NodeMsg
from ros_bt_py.node import Node, define_bt_node 
from ros_bt_py.node_config import NodeConfig, OptionRef
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal
from tf.transformations import quaternion_from_euler

navigation_goals = rospy.get_param('/IDOG1/nav_goals')
print(navigation_goals)

nav_goal1 = list(map(float, navigation_goals[0].split()))
print(nav_goal1)

navigation_goals = navigation_goals[1:]
print(navigation_goals)
rospy.set_param('/IDOG1/nav_goals', navigation_goals)

goal = MoveBaseGoal()
# goal.target_pose.header.frame_id = 'map'
goal.target_pose.pose.position.x = nav_goal1[0]
goal.target_pose.pose.position.y = nav_goal1[1]
goal.target_pose.pose.position.z = nav_goal1[2]

q = quaternion_from_euler(0, 0, 0)
goal.target_pose.pose.orientation.x = nav_goal1[3]
goal.target_pose.pose.orientation.y = nav_goal1[4]
goal.target_pose.pose.orientation.z = nav_goal1[5]
goal.target_pose.pose.orientation.w = nav_goal1[6]

print(goal.target_pose.pose.position.x)
print(goal.target_pose.pose.position.y)
print(goal.target_pose.pose.position.z)
print(goal.target_pose.pose.orientation.x)
print(goal.target_pose.pose.orientation.y)
print(goal.target_pose.pose.orientation.z)
print(goal.target_pose.pose.orientation.w)