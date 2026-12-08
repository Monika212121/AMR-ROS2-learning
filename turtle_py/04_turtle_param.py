#!/usr/bin/env python3

# type: ignore

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32
from geometry_msgs.msg import Twist



class CircleDrawer(Node):    
    def __init__(self):
        super().__init__('circle_mover_node')

        # declare parameters
        self.declare_parameter('linear_speed', 2.0)
        self.declare_parameter('angular_speed', 1.0)

        # get parameter value in real-time
        # case1: When we pass parameter only while started running a node
        self.linear_speed = self.get_parameter('linear_speed').value
        self.angular_speed = self.get_parameter('angular_speed').value

        # create publisher
        self.publisher_ = self.create_publisher(Twist,'/turtle1/cmd_vel',10)

        # create timer to publish velocity, continuously every 10 Hz
        self.timer = self.create_timer(0.1, self.move_turtle)

    
    
    def move_turtle(self):

        # create message
        msg = Twist()

        # case2: When we pass parameter in real-time
        self.linear_speed = self.get_parameter('linear_speed').value
        self.angular_speed = self.get_parameter('angular_speed').value
        
        # forward speed
        msg.linear.x = self.linear_speed                          # m/s

        # turning speed
        msg.angular.z = self.angular_speed                         # rad/s
        
        # publish message
        self.publisher_.publish(msg)



def main():
        rclpy.init()
        node = CircleDrawer()
        rclpy.spin(node)
        rclpy.shutdown()


if __name__ == "__main__":
    main()
