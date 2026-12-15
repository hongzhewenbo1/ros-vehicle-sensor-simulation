#!/usr/bin/env python3

import rospy
import rospkg
from gazebo_msgs.srv import SpawnModel, DeleteModel
from geometry_msgs.msg import Pose, Point, Quaternion
import xml
from gazebo_ros import gazebo_interface

def delete_model(name):
	d = rospy.ServiceProxy('gazebo/delete_model', DeleteModel)
	d.call(name)

def change_model_cb(srv):
	spawner = rospy.ServiceProxy('gazebo/spawn_urdf_model', SpawnModel)
	model_name = srv.model_name
	model_path = rospkg.RosPack().get_path('tiguan_description') + '/urdf/'+model_name+'.urdf'
	with open(model_path, 'r') as f:
		temp = f.read()
	xml_parsed = xml.etree.ElementTree.fromstring(temp)
	temp = xml.etree.ElementTree.tostring(xml_parsed)
	model_xml = temp.decode(encoding='ascii')
	robot_namespace = ''
	initial_pose = Pose(Point(0, 0, 0), Quaternion(0, 0, 0, 0))
	reference_frame = 'world'
	res = spawner.call(model_name, model_xml, robot_namespace, initial_pose, reference_frame)
	# res = spawner.call(model_name, model_xml)
	print(res)
	return res

def change_model_server():
	rospy.init_node("change_model")
	rospy.Service('change_model', SpawnModel, change_model_cb)
	rospy.spin()
	
	
if __name__ == '__main__':
    change_model_server()
