import math
import os
from typing import Any, Dict, List

from ament_index_python.packages import get_package_share_directory
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import rclpy
from rclpy.node import Node
import yaml


def yaw_to_quaternion(yaw: float) -> Dict[str, float]:
    half_yaw = yaw * 0.5
    return {
        'x': 0.0,
        'y': 0.0,
        'z': math.sin(half_yaw),
        'w': math.cos(half_yaw),
    }


class GezginNode(Node):
    def __init__(self) -> None:
        super().__init__('gezgin_node')

        default_params_path = os.path.join(
            get_package_share_directory('tb3_gezgin_py'),
            'config',
            'waypoints.yaml',
        )
        self.declare_parameter('params_file', default_params_path)
        params_file = self.get_parameter('params_file').get_parameter_value().string_value

        self.frame_id, self.waypoints = self._load_waypoints(params_file)
        self.get_logger().info('=== TurtleBot3 5-Point Navigator ===')
        self.get_logger().info(f'Loading waypoints from {params_file}...')

    def _load_waypoints(self, path: str) -> tuple[str, List[Dict[str, Any]]]:
        with open(path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f) or {}

        node_params = data.get('gezgin_node', {}).get('ros__parameters', data)
        frame_id = node_params.get('frame_id', 'map')
        waypoints = node_params.get('waypoints', [])
        if len(waypoints) != 5:
            self.get_logger().warn(f'Beklenen 5 nokta yerine {len(waypoints)} nokta bulundu.')
        return frame_id, waypoints

    def create_pose(self, x: float, y: float, yaw: float) -> PoseStamped:
        pose = PoseStamped()
        pose.header.frame_id = self.frame_id
        pose.header.stamp = self.get_clock().now().to_msg()
        pose.pose.position.x = float(x)
        pose.pose.position.y = float(y)
        pose.pose.position.z = 0.0

        q = yaw_to_quaternion(float(yaw))
        pose.pose.orientation.x = q['x']
        pose.pose.orientation.y = q['y']
        pose.pose.orientation.z = q['z']
        pose.pose.orientation.w = q['w']
        return pose

    def run_navigation(self) -> None:
        navigator = BasicNavigator()
        navigator.waitUntilNav2Active()

        success_count = 0
        for idx, wp in enumerate(self.waypoints, start=1):
            name = wp.get('name', f'Point {idx}')
            goal_pose = self.create_pose(wp['x'], wp['y'], wp.get('yaw', 0.0))

            self.get_logger().info(
                f'[{idx}/{len(self.waypoints)}] Hedefe gidiliyor: {name} '
                f'(x={wp["x"]:.2f}, y={wp["y"]:.2f})'
            )
            navigator.goToPose(goal_pose)

            while not navigator.isTaskComplete():
                rclpy.spin_once(self, timeout_sec=0.2)

            result = navigator.getResult()
            if result == TaskResult.SUCCEEDED:
                success_count += 1
                print(f'{name}: reached successfully!')
                self.get_logger().info(f'{name}: reached successfully!')
            elif result == TaskResult.CANCELED:
                print(f'{name}: canceled!')
                self.get_logger().warn(f'{name}: canceled!')
            else:
                print(f'{name}: failed!')
                self.get_logger().error(f'{name}: failed!')

        summary = f'All {success_count}/{len(self.waypoints)} points completed!'
        print(summary)
        self.get_logger().info(summary)


def main(args: List[str] | None = None) -> None:
    rclpy.init(args=args)
    node = GezginNode()
    try:
        node.run_navigation()
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
