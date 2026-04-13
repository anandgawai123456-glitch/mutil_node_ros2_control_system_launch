import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import serial

class SensorNode(Node):
    def __init__(self):
        super().__init__('sensor_node')

        self.pub = self.create_publisher(Float32, '/distance', 10)

        self.ser = serial.Serial('/dev/ttyACM0', 115200, timeout=1)

        self.timer = self.create_timer(0.2, self.read_serial)

    def read_serial(self):
        if self.ser.in_waiting > 0:
            line = self.ser.readline().decode(errors='ignore').strip()
            try:
                distance = float(line)

                msg = Float32()
                msg.data = distance
                self.pub.publish(msg)

            except:
                pass

def main():
    rclpy.init()
    node = SensorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
