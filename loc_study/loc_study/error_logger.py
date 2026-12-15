import csv
import math
from collections import deque

import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from geometry_msgs.msg import PoseWithCovarianceStamped

def yaw_of(q):
    return math.atan2(
        2.0 * (q.w * q.z + q.x * q.y),
        1.0 - 2.0 * (q.y * q.y + q.z * q.z)
    )

def wrap(a):
    return math.atan2(math.sin(a), math.cos(a))

def stamp_seconds(stamp):
    return stamp.sec + stamp.nanosec / 1e9

class ErrorLogger(Node):
    def __init__(self):
        super().__init__('error_logger')

        self.declare_parameter('out', 'run.csv')
        out = self.get_parameter('out').value

        self.file = open(out, 'w', newline='')
        self.writer = csv.writer(self.file)
        self.writer.writerow([
            'time', 'pos_err', 'yaw_err', 'std_x', 'std_y'
        ])

        self.odom_buffer = deque(maxlen=200)
        self.first_stamp = None
        self.rows_written = 0

        self.odom_sub = self.create_subscription(
            Odometry, '/odom', self.odom_cb, 50
        )
        self.amcl_sub = self.create_subscription(
            PoseWithCovarianceStamped,
            '/amcl_pose',
            self.amcl_cb,
            50
        )

        self.get_logger().info(f'Logging to {out}')

    def odom_cb(self, msg):
        stamp = stamp_seconds(msg.header.stamp)
        p = msg.pose.pose.position
        yaw = yaw_of(msg.pose.pose.orientation)
        self.odom_buffer.append((stamp, p.x, p.y, yaw))

    def amcl_cb(self, msg):
        if not self.odom_buffer:
            return

        stamp = stamp_seconds(msg.header.stamp)
        odom = min(self.odom_buffer, key=lambda item: abs(item[0] - stamp))
        delta = abs(odom[0] - stamp)

        if delta > 0.1:
            return

        _, tx, ty, tyaw = odom

        pose = msg.pose.pose
        ex = pose.position.x
        ey = pose.position.y
        eyaw = yaw_of(pose.orientation)

        pos_err = math.hypot(ex - tx, ey - ty)
        yaw_err = wrap(eyaw - tyaw)

        cov = msg.pose.covariance
        std_x = math.sqrt(max(0.0, cov[0]))
        std_y = math.sqrt(max(0.0, cov[7]))

        if self.first_stamp is None:
            self.first_stamp = stamp

        elapsed = stamp - self.first_stamp

        self.writer.writerow([
            elapsed, pos_err, yaw_err, std_x, std_y
        ])
        self.file.flush()
        self.rows_written += 1

    def destroy_node(self):
        self.get_logger().info(
            f'Logger saved {self.rows_written} synchronized samples'
        )
        self.file.close()
        super().destroy_node()

def main(args=None):
    rclpy.init(args=args)
    node = ErrorLogger()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

if __name__ == '__main__':
    main()
