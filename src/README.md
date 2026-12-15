-------------Preparation---------------

Install several feature packages. Open a terminal and enter :
Note: If the installation process encounters a body temperature y/N: Just enter y and enter. Please replace noetic with the version of ros used during the installation itself. If ubuntu18.04 uses melodic, then the first installation command should be changed to：sudo apt-get install ros-melodic-rosbridge-server.

1.sudo apt-get install ros-noetic-rosbridge-server

2.sudo apt install ros-noetic-tf2-web-republisher

3.sudo apt install ros-noetic-web-video-server

4.sudo apt install ros-noetic-rosapi

5.sudo apt install ros-noetic-velodyne

6.sudo apt install ros-noetic-rospy


Put the av_sensor_sim folder in the code.zip archive into the ubuntu system home directory, then open the folder and open a terminal under the av_sensor_sim folder path and type: catkin_make to compile.


-------------Usage---------------

To use it, open a terminal and type:
roslaunch tiguan_gazebo sensor_sim_gazebo.launch
This step is to open the gazebo simulation, currently just opened when the vehicle is removed, it needs to follow up on the web page manually choose to add.

Open a new terminal window and type :
roslaunch tiguan_gazebo data_trans.launch
This step is to open the 6 function packages installed in the preparation work, and write them together in one file for ease of use.

Go to the av_sensor_sim/src/sensor_sim_web/html folder and open the index.html file with google chrome browser which opens the main page.
Select the video, radar or ultrasound sensor topic you want to view to subscribe and view the corresponding effect.
