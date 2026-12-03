import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from vision_msgs.msg import Detection2DArray, Detection2D
from vision_msgs.msg import ObjectHypothesisWithPose
from cv_bridge import CvBridge
from src.detector import Detector
import yaml


class DetectionNode(Node):
    def __init__(self):
        super().__init__("detection_node")

        with open("config/detector.yaml", "r") as file:
            config = yaml.safe_load(file)

        self.detector = Detector(
            config["model_path"],
            config["confidence"]
        )

        self.bridge = CvBridge()

        self.subscription = self.create_subscription(
            Image, "/camera/image_raw", self.process_image, 10
        )

        self.publisher = self.create_publisher(
            Detection2DArray, "/vision/detections", 10
        )

    def process_image(self, message):
        frame = self.bridge.imgmsg_to_cv2(
            message, desired_encoding="bgr8"
        )

        results = self.detector.detect(frame)
        detections = self.detector.get_detections(results)

        output = Detection2DArray()
        output.header = message.header

        for detection in detections:
            obj = Detection2D()
            obj.header = message.header

            obj.bbox.center.position.x = detection["center_x"]
            obj.bbox.center.position.y = detection["center_y"]
            obj.bbox.size_x = detection["width"]
            obj.bbox.size_y = detection["height"]

            hypothesis = ObjectHypothesisWithPose()
            hypothesis.hypothesis.class_id = detection["class_name"]
            hypothesis.hypothesis.score = detection["confidence"]

            obj.results.append(hypothesis)
            output.detections.append(obj)

        self.publisher.publish(output)


def main():
    rclpy.init()
    node = DetectionNode()

    try:
        rclpy.spin(node)

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
