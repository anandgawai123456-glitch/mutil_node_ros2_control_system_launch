# 🤖 ROS2 + ESP32 Autonomous Obstacle Avoidance Robot

## 📌 Overview
This project demonstrates a multi-node ROS2 system integrated with ESP32 hardware.

The robot reads distance using an ultrasonic sensor and controls a motor based on obstacle detection.

---

## 🧠 System Architecture

Sensor Node → Brain Node → Motor Node → ESP32

- **sensor_node**: Reads distance from ESP32 via serial
- **brain_node**: Makes decision (STOP / RUN)
- **motor_node**: Sends command to motor
- **display_node**: Shows clean output

---

## ⚙️ Hardware Used

- ESP32 WROOM
- Ultrasonic Sensor (HC-SR04)
- DC Motor (2-wire micro motor)
- Transistor (MJ13003)
- Voltage Divider

---

## 📡 ROS2 Topics

- `/distance` → sensor data
- `/motor_cmd` → motor command

---

## 🚀 How to Run

```bash
cd ~/ros2_ws
colcon build
source install/setup.bash
ros2 launch my_robot robot_launch.py
