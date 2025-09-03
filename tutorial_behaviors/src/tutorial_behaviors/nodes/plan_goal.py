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

# This node is used for planning robot goals

@define_bt_node(NodeConfig(
    options={},
    inputs={},
    outputs={'client': actionlib.SimpleActionClient},
    max_children=0,
    version  = "2.0.0",))
class PlanGoal(Node):

    def _do_setup(self):
        pass

    def _do_tick(self):

        robot_name = os.getenv('ROBOT_NAME')
        
        # Get an action client
        client = actionlib.SimpleActionClient('move_base', MoveBaseAction)
        client.wait_for_server()

        navigation_goals = rospy.get_param('/' + robot_name + '/nav_goals')
        nav_goal1 = list(map(float, navigation_goals[0].split()))
        navigation_goals = navigation_goals[1:]
        rospy.set_param('/' + robot_name + '/nav_goals' , navigation_goals)        
       
	
	#TODO: Get goal information dynamically
        # Define the goal
        goal = MoveBaseGoal()
        goal.target_pose.header.frame_id = 'map'
        goal.target_pose.pose.position.x = nav_goal1[0]
        goal.target_pose.pose.position.y = nav_goal1[1]
        goal.target_pose.pose.position.z = nav_goal1[2]

        q = quaternion_from_euler(0, 0, 0)
        goal.target_pose.pose.orientation.x = nav_goal1[3]
        goal.target_pose.pose.orientation.y = nav_goal1[4]
        goal.target_pose.pose.orientation.z = nav_goal1[5]
        goal.target_pose.pose.orientation.w = nav_goal1[6]
        rospy.loginfo("Plan goal executed")
        client.send_goal(goal)
        
        self.outputs["client"]  = client 

        rospy.sleep(2)


        if not hasattr(self, 'client'):
            rospy.loginfo("Initializing move_base action client...")
            self.client = actionlib.SimpleActionClient('move_base', MoveBaseAction)
            rospy.loginfo("Waiting for the move base action server...")
            self.client.wait_for_server()
            rospy.loginfo("Connected to move_base action action server")

            self.goal_received = False
            self.current_goal = None 

            rospy.Subscriber('move_base_simple/goal', PoseStamped, self.goal_callback)

        if not self.goal_received:
            rospy.loginfo_throttle(1, "Waiting for a goal from rviz...")
            return NodeMsg.RUNNING
        
        goal = MoveBaseGoal()
        goal.target_pose= self.current_goal
        rospy.loginfo("Sending goal to move_base..")
        self.client.send_goal(goal)
        self.outputs["client"] = self.client
        self.goal_received = False 

        return NodeMsg.SUCCESS

    def _do_shutdown(self):
        pass

    def _do_reset(self):
        return NodeMsg.IDLE

    def _do_untick(self):
        return NodeMsg.IDLE
