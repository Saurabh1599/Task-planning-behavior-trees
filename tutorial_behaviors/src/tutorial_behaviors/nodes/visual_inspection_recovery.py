import rospy 

from ros_bt_py_msgs.msg import Node as NodeMsg
from ros_bt_py.node import Node, define_bt_node 
from ros_bt_py.node_config import NodeConfig, OptionRef

# This node implements recovery behavior in case of failure in navigation 

@define_bt_node(NodeConfig(
    options={},
    inputs={},
    outputs={'output': str},
    max_children=0,
    version  = "2.0.0",))
class VisualInspectionRecovery(Node):

    def _do_setup(self):
        pass

    def _do_tick(self):
        self.outputs["output"] = "Recovery behavior executed"
        return NodeMsg.SUCCESS

    def _do_shutdown(self):
        pass

    def _do_reset(self):
        return NodeMsg.IDLE

    def _do_untick(self):
        return NodeMsg.IDLE