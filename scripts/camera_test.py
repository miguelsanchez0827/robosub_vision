import cv2
from src.camera import Camera

camera = Camera()

try:
    while True:
        frame = camera.read()

        cv2.imshow("RoboSub Camera Test", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    camera.release()
    cv2.destroyAllWindows()
