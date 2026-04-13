import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Int32

class BrainNode(Node):
    def __init__(self):
        super().__init__('brain_node')

        self.sub = self.create_subscription(
            Float32,
            '/distance',
            self.callback,
            10
        )

        self.pub = self.create_publisher(Int32, '/motor_cmd', 10)

    def callback(self, msg):
        cmd = Int32()

        if msg.data < 15:
            cmd.data = 0
        else:
            cmd.data = 150

        self.pub.publish(cmd)

def main():
    rclpy.init()
    node = BrainNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
