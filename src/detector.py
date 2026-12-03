from ultralytics import YOLO


class Detector:
    def __init__(self, model_path="yolo26n.pt", confidence=0.5):
        self.model = YOLO(model_path)
        self.confidence = confidence

    def detect(self, frame):
        results = self.model.predict(
            frame,
            conf=self.confidence,
            verbose=False
        )

        return results[0]

    def get_detections(self, results):
        detections = []

        frame_height, frame_width = results.orig_shape

        for box in results.boxes:
            class_id = int(box.cls[0])
            confidence = float(box.conf[0])

            x1, y1, x2, y2 = box.xyxy[0].tolist()

            width = x2 - x1
            height = y2 - y1

            center_x = (x1 + x2) / 2
            center_y = (y1 + y2) / 2

            offset_x = center_x - frame_width / 2
            offset_y = center_y - frame_height / 2

            detections.append({
                "class_id": class_id,
                "class_name": results.names[class_id],
                "confidence": confidence,
                "bbox": [x1, y1, x2, y2],
                "width": width,
                "height": height,
                "center_x": center_x,
                "center_y": center_y,
                "offset_x": offset_x,
                "offset_y": offset_y
            })

        return detections
