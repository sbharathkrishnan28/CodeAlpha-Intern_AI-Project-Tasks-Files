from src.detection.models import get_model

class ObjectTracker:
    def __init__(self):
        self.model = get_model()

    def track(self, frame, persist=True):
        # Use YOLO's built-in tracking (bytetrack by default, or botsort)
        # We pass persist=True to keep identities across frames
        # classes=[0] to track only 'person', removing it tracks everything
        results = self.model.track(frame, persist=persist, conf=0.3, verbose=False)
        return results[0]
