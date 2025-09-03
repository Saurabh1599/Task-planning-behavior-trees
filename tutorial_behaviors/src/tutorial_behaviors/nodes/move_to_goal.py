import rospy
import actionlib
import yaml
import os
import move_base_msgs
from ros_bt_py_msgs.msg import Node as NodeMsg
from std_msgs.msg import Bool
from ros_bt_py.node import Node, define_bt_node 
from ros_bt_py.node_config import NodeConfig, OptionRef
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal, MoveBaseActionResult

# This node is for robot navigation

@define_bt_node(NodeConfig(
    options={},
    inputs={'client': actionlib.SimpleActionClient},
    outputs={},
    max_children=0,
    version  = "2.0.0",))
    
class MoveToGoal(Node):

    def _do_setup(self):
        pass

    def _do_tick(self):
        
        # The action client is received as an input from the PlanGoal node
        client = self.inputs["client"]

        kill_pub = rospy.Publisher('/kill/operation', Bool, queue_size=1)
        msg = Bool()
        msg.data = False    
        kill_pub.publish(msg)
        rospy.loginfo("Move to goal executed")

        client.wait_for_result()
    
        if client.get_result():
            msg.data = True
            kill_pub.publish(msg)
            rospy.loginfo("Command to stop the robot sent")

        return NodeMsg.SUCCESS
        
    def _do_shutdown(self):
        pass

    def _do_reset(self):
        return NodeMsg.IDLE

    def _do_untick(self):
        return NodeMsg.IDLE

# tutorial_behaviors.nodes.move_to_goal
