import rospy

# Import the ROS message class under a different name
# to avoid confusion. We need it for the node state names.
from ros_bt_py_msgs.msg import Node as NodeMsg

# We need these to define a Node.
from ros_bt_py.node import Node, define_bt_node 
from ros_bt_py.node_config import NodeConfig, OptionRef

@define_bt_node(NodeConfig(
    options={'param_name': str}, 
    inputs={},
    outputs={'output': str}, 
    max_children=0,
    version  = "2.0.0",))
    
class ConditionNode(Node):
   
    def _do_setup(self):
        pass

    def _do_tick(self):

        if rospy.has_param(self.options['param_name']):
            self.param_value = rospy.get_param(self.options['param_name'])
            self.outputs["output"] = self.param_value
            
            # To avoid compatibility issues, booleans are not used, strings are used instead.
            if self.param_value == "true":
                return NodeMsg.SUCCESS
            elif self.param_value == "false":
                return NodeMsg.FAILED
        else:
            rospy.logwarn("Parameter does not exist on the ROS parameter server")
            return NodeMsg.FAILED
        

    def _do_shutdown(self):
        pass

    def _do_reset(self):
        return NodeMsg.IDLE

    def _do_untick(self):
        return NodeMsg.IDLE
    
