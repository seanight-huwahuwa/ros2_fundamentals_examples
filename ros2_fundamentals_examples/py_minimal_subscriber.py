#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPySubscriber(Node):
    """Create a minimal subscriber node.
    """
    def __init__(self):
        """Create a custom node class for subscribing to messages.
        """
        # Initialize the node with a name
        super().__init__('minimal_py_subscriber')

        # Create a subscriber on the topic with a queue size of 10 messages
        self.subscription = self.create_subscription(
            String,
            '/py_example_topic',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        """Callback function executed when a message is received.
        """
        # Log the received message
        self.get_logger().info('I heard: "%s"' % msg.data)

def main(args=None):
    """Main function for the subscriber node.
    """
    # Initialize the ROS 2 Python client library
    rclpy.init(args=args)

    # Create an instance of the MinimalPySubscriber node
    minimal_py_subscriber = MinimalPySubscriber()

    # Spin the node to keep it active and listening for messages
    rclpy.spin(minimal_py_subscriber)

    # Clean up and shutdown
    minimal_py_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()