import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

ROUTE = [
    (0.15, 0.0, 10.0),
    (0.0, 0.3, 5.2),
    (0.15, 0.0, 8.0),
    (0.0, 0.3, 5.2),
    (0.15, 0.0, 10.0),
    (0.0, 0.0, 1.0),
]


class RouteDriver(Node):

    def __init__(self):
        super().__init__('route_driver')
        self.pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.step = 0
        self.step_start = self.get_clock().now()
        self.done = False
        self.create_timer(0.1, self.tick)

    def tick(self):
        if self.done:
            return

        if self.step >= len(ROUTE):
            self.pub.publish(Twist())
            self.get_logger().info('Route finished')
            self.done = True
            return

        v, w, dur = ROUTE[self.step]
        elapsed = (self.get_clock().now() -
                   self.step_start).nanoseconds * 1e-9

        if elapsed >= dur:
            self.step += 1
            self.step_start = self.get_clock().now()
            return

        cmd = Twist()
        cmd.linear.x = v
        cmd.angular.z = w
        self.pub.publish(cmd)


def main(args=None):
    rclpy.init(args=args)
    node = RouteDriver()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
