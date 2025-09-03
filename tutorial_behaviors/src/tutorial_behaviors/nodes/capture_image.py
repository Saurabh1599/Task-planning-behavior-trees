import roslaunch.parent
import roslaunch.rlutil
import rospy
import roslaunch

from ros_bt_py_msgs.msg import Node as NodeMsg
from std_msgs.msg import Bool
from ros_bt_py.node import Node, define_bt_node 
from ros_bt_py.node_config import NodeConfig, OptionRef
# from documentation_service.srv import ImageCapture 


# This node is for launching the camera

@define_bt_node(NodeConfig(
    options={},
    inputs={},
    outputs={},
    max_children=0,
    version  = "2.0.0",))
    
class CaptureImage(Node):

    def _do_setup(self):
        pass

    def _do_tick(self):
        service_name='capture_image_service'
        rospy.wait_for_service(service_name)

        if rospy.has_param('camera_on_status'):
            camera_on_status = rospy.get_param('camera_on_status')

            if camera_on_status=='true':
                if rospy.has_param('camera_topic'):
                    topic_name = rospy.get_param('camera_topic')
                else:
                    rospy.logwarn("camera_topic parameter does not exist.")
                    return NodeMsg.FAILURE
                if topic_name == '':
                    topic_name = "/NUC/usb_cam/image_raw"
                   
                if rospy.has_param('image_file_name'):
                    file_name = rospy.get_param('image_file_name')
                else:
                    rospy.logwarn("image_file_name parameter does not exist.")
                    return NodeMsg.FAILURE
                if file_name == '':
                    file_name = "output.png"
                
                client = rospy.ServiceProxy(service_name, ImageCapture)
                response = client(topic_name, file_name)
                print(response)
                rospy.loginfo("Real sense camera launch started")
                return NodeMsg.SUCCESS
            else:
                rospy.logwarn("'image_capture_status' parameter does not exist.")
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
    
