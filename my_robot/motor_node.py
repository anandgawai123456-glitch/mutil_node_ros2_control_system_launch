import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class MotorNode(Node):
    def __init__(self):
        super().__init__('motor_node')

        self.sub = self.create_subscription(
            Int32,
            '/motor_cmd',
            self.callback,
            10
        )

    def callback(self, msg):
        if msg.data == 0:
            print("Motor OFF")
        else:
            print("Motor ON")

def main():
    rclpy.init()
    node = MotorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
