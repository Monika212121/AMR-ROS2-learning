#!/usr/bin/env python3

# type: ignore

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class NumberSubscriber(Node):    
    def __init__(self):
        super().__init__('number_subscriber_node')

        # create subscriber
        self.subscriber = self.create_subscription(Int32, 'numbers_top', self.listener_callback, 10)

        # sum variable
        self.sum = 0

        self.get_logger().info('Number subscriber started')

    
    
    def listener_callback(self, msg):

        # add received number to sum
        self.sum += msg.data

        # log received number and current sum
        self.get_logger().info(f'Received: {msg.data}, Sum: {self.sum}')




def main():
        rclpy.init()
        node = NumberSubscriber()
        rclpy.spin(node)
        rclpy.shutdown()


if __name__ == "__main__":
    main()
