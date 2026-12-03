import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from src.camera import Camera


class CameraNode(Node):
    def __init__(self):
        super().__init__("camera_node")

        self.camera = Camera()
        self.bridge = CvBridge()

        self.publisher = self.create_publisher(
            Image, "/camera/image_raw", 10
        )

        self.timer = self.create_timer(0.1, self.publish_image)

    def publish_image(self):
        frame = self.camera.read()

        message = self.bridge.cv2_to_imgmsg(
            frame, encoding="bgr8"
        )

        message.header.stamp = self.get_clock().now().to_msg()
        message.header.frame_id = "camera"

        self.publisher.publish(message)


def main():
    rclpy.init()
    node = CameraNode()

    try:
        rclpy.spin(node)

    finally:
        node.camera.release()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
