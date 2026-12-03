import cv2


class Camera:
    def __init__(self, device=0, width=1280, height=720):
        self.cap = cv2.VideoCapture(device)

        if not self.cap.isOpened():
            self.cap.release()
            raise RuntimeError("Could not open camera")

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

    def read(self):
        success, frame = self.cap.read()

        if not success:
            raise RuntimeError("Could not read camera frame")

        return frame

    def release(self):
        self.cap.release()