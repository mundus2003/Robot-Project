import rclpy
from rclpy.node import Node


class DashboardNode(Node):
    def __init__(self):
        super().__init__('dashboard_node')
        self.get_logger().info('Dashboard node started')


def main(args=None):
    rclpy.init(args=args)
    node = DashboardNode()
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
