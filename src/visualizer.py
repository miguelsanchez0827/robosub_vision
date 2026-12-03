
import cv2


def draw_detections(frame, detections):
    height, width = frame.shape[:2]

    # Draw the center of the camera frame
    frame_center = (width // 2, height // 2)

    cv2.drawMarker(frame, frame_center, (255, 255, 255))

    for detection in detections:
        center_x = int(detection["center_x"])
        center_y = int(detection["center_y"])

        offset_x = detection["offset_x"]
        offset_y = detection["offset_y"]

        # Draw the center of the detected object
        cv2.circle(frame, (center_x, center_y), 5,
                   (0, 255, 0), -1)

        # Draw a line between both centers
        cv2.line(frame, frame_center, (center_x, center_y),
                 (0, 255, 0), 2)

        text = f"X: {offset_x:.1f} Y: {offset_y:.1f}"

        cv2.putText(frame, text,
                    (center_x, center_y - 15),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (0, 255, 0), 2)

    return frame
