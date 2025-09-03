import roslaunch.parent
import roslaunch.rlutil
import rospy
import roslaunch

from ros_bt_py_msgs.msg import Node as NodeMsg
from std_msgs.msg import Bool
from ros_bt_py.node import Node, define_bt_node 
from ros_bt_py.node_config import NodeConfig, OptionRef
from ros_launcher.srv import fileLaunch 


# This node is for launching the camera

@define_bt_node(NodeConfig(
    options={},
    inputs={},
    outputs={},
    max_children=0,
    version  = "2.0.0",))
class LaunchCamera(Node):

    def _do_setup(self):
        pass

    def _do_tick(self):
        service_name='/NUC/launch_file'
        rospy.wait_for_service(service_name)

        if rospy.has_param('camera_on_status'):
            camera_on_status = rospy.get_param('camera_on_status')
            
            #TODO:Camera name/package as a configuration option
            if camera_on_status=='false': # Param values used are string types and not booleans
                # file_launch = fileLaunch()
                #package_name = 'realsense2_camera'
                #launch_file_name = 'rs_camera.launch'
                package_name = 'usb_cam'
                launch_file_name = 'usb_cam-test.launch'
            
                client = rospy.ServiceProxy(service_name, fileLaunch)
                response = client(package_name, launch_file_name)
                rospy.set_param('camera_on_status', 'true')
                print(response)
                rospy.loginfo("Real sense camera launch started")
                return NodeMsg.SUCCESS
            else:
                rospy.logwarn("Error")
                return NodeMsg.FAILURE
        else:
            rospy.logwarn("'camera_on_status' parameter does not exist.")
            return NodeMsg.FAILURE
        
        #except Exception as e:
         #   rospy.logerr(str(e))
          #  return NodeMsg.FAILURE
        
    def _do_shutdown(self):
        pass

    def _do_reset(self):
        return NodeMsg.IDLE

    def _do_untick(self):
        return NodeMsg.IDLE
    
# tutorial_behaviors.nodes.launch_camera

# package_name: realsense2_camera
# file_name: rs_camera.launch
