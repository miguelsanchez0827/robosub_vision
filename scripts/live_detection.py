
import cv2
import yaml
from src.camera import Camera
from src.detector import Detector
from src.visualizer import draw_detections

with open("config/camera.yaml", "r") as file:
    camera_config = yaml.safe_load(file)

with open("config/detector.yaml", "r") as file:
    detector_config = yaml.safe_load(file)

detector = Detector(
    detector_config["model_path"],
    detector_config["confidence"]
)

camera = Camera(
    camera_config["device"],
    camera_config["width"],
    camera_config["height"]
)

try:
    while True:
        frame = camera.read()

        results = detector.detect(frame)
        detections = detector.get_detections(results)

        annotated_frame = results.plot()
        annotated_frame = draw_detections(
            annotated_frame, detections
        )

        cv2.imshow("RoboSub Object Detection", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    camera.release()
    cv2.destroyAllWindows()
