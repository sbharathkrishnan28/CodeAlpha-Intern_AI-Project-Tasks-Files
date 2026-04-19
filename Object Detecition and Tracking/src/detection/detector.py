from src.detection.models import get_model

class ObjectDetector:
    def __init__(self):
        self.model = get_model()

    def detect(self, frame):
        # returns the Results object from Ultralytics
        # conf=0.3 to reduce false positives but catch most objects
        results = self.model(frame, stream=False, conf=0.3)
        return results[0]
