import cv2

class VideoStream:
    def __init__(self, source):
        # source can be 0 or 'static/uploads/video.mp4'
        self.source = source
        self.cap = cv2.VideoCapture(self.source)

    def get_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return None
        return frame

    def release(self):
        if self.cap:
            self.cap.release()
