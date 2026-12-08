#!/usr/bin/env python3

# type: ignore

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class NumberPublisher(Node):    
    def __init__(self):
        super().__init__('number_publisher_node')

        # create publisher
        self.publisher = self.create_publisher(Int32, 'numbers_top', 10)

        # create timer
        self.timer = self.create_timer(1.0, self.timer_callback)

        # counter variable
        self.counter = 1

        self.get_logger().info('Number publisher started')

    
    
    def timer_callback(self):
        # create message
        msg = Int32()
        msg.data = self.counter
        
        # publish message
        self.publisher.publish(msg)

        # log what we published
        self.get_logger().info(f'Publishing: {self.counter}')

        # increament counter
        self.counter += 1



def main():
        rclpy.init()
        node = NumberPublisher()
        rclpy.spin(node)
        rclpy.shutdown()


if __name__ == "__main__":
    main()
