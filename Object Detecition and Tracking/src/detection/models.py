from ultralytics import YOLO

# Global singleton — loaded lazily on first use
_yolo_model = None

def get_model():
    global _yolo_model
    if _yolo_model is None:
        print("Loading YOLO model (yolov8n.pt)... This may take a moment on first run.")
        _yolo_model = YOLO('yolov8n.pt')
        print("YOLO model loaded successfully!")
    return _yolo_model
