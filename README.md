# Vehicle Sensor Simulation with ROS & Gazebo – Web UI for Sensor Positioning

Bachelor's thesis project at TU Berlin (DAI-Labor, 2022):
**"Development of an UI for an Optimal Sensor Positioning for Autonomous Vehicles"**

📄 Thesis: [docs/bachelor-thesis.pdf](docs/bachelor-thesis.pdf)

A Gazebo simulation of a car equipped with cameras, LiDAR, ultrasonic sensors and an IMU, plus a browser UI that connects to ROS over WebSockets. In the UI you can switch the vehicle model, choose a sensor and view its live data (camera stream, point cloud, range readings), to compare sensor set-ups before building them into a real vehicle.

## Architecture

```
Gazebo (vehicle + sensors)  ──►  ROS topics  ──►  rosbridge (WebSocket) / web_video_server / tf2_web_republisher
                                                              │
                                     Browser UI (roslibjs, ros3djs) ◄──┘
                                     – choose car model (Tiguan, SUV, Cadillac, …)
                                     – choose sensor, view camera / point cloud / sonar data
```

## Repository layout

| Path | Content |
|---|---|
| `src/tiguan_description/` | URDF/Xacro vehicle models and sensor definitions (6 cameras, Velodyne VLP-16 LiDAR, 5 ultrasonic sensors, IMU, Kinect) |
| `src/tiguan_gazebo/` | Launch files, Gazebo worlds and Python nodes: `change_model.py` (swap the vehicle at runtime), `laser2pc.py` (laser scan → point cloud) |
| `src/sensor_sim_web/` | Web UI (HTML/JavaScript, roslibjs, ros3djs, MJPEG canvas) |

## Run it (Ubuntu 20.04 + ROS Noetic)

```bash
sudo apt install ros-noetic-gazebo-ros ros-noetic-rosbridge-server ros-noetic-tf2-web-republisher \
                 ros-noetic-web-video-server ros-noetic-rosapi ros-noetic-velodyne-simulator

mkdir -p ~/av_sensor_sim && cp -r src ~/av_sensor_sim/ && cd ~/av_sensor_sim
catkin_make && source devel/setup.bash

roslaunch tiguan_gazebo sensor_sim_gazebo.launch   # terminal 1: Gazebo simulation
roslaunch tiguan_gazebo data_trans.launch          # terminal 2: rosbridge, video server, helper nodes
# then open src/sensor_sim_web/html/index.html in Chrome
```

## Status

Re-checked in December 2026 in a ROS Noetic Docker container: `catkin_make` builds the workspace, the vehicle and sensor models (URDF/Xacro) parse without errors and the launch file resolves. Gazebo needs a desktop (GUI) to show the simulation, so the full UI was not re-run.

## Tech

ROS Noetic · Gazebo · URDF/Xacro · Python (rospy) · rosbridge · roslibjs / ros3djs · JavaScript / HTML

## Note on 3D models

The vehicle meshes in `src/tiguan_description/meshes/` are third-party models used for simulation only.
