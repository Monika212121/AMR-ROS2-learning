#!/usr/bin/env python3

# type: ignore

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32
from geometry_msgs.msg import Twist



class CircleDrawer(Node):    
    def __init__(self):
        super().__init__('circle_mover_node')

        # create publisher
        self.publisher_ = self.create_publisher(Twist,'/turtle1/cmd_vel',10)

        # create timer to publish velocity, continuously every 10 Hz
        self.timer = self.create_timer(0.1, self.move_turtle)

        # for moving turtle in spiral
        self.counter = 0
    
    
    def move_turtle(self):

        # create message
        msg = Twist()
        
        # forward speed
        msg.linear.x = 1.0 + self.counter          # m/s

        # turning speed
        msg.angular.z = 1.0                         # rad/s
        
        # publish message
        self.publisher_.publish(msg)

        self.counter += 0.01                        # for spiral motion


def main():
        rclpy.init()
        node = CircleDrawer()
        rclpy.spin(node)
        rclpy.shutdown()


if __name__ == "__main__":
    main()
