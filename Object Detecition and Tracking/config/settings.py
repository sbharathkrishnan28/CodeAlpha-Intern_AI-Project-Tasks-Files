import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'a-very-secret-key'
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
    PROCESSED_FOLDER = os.path.join(BASE_DIR, 'static', 'processed')
    YOLO_MODEL_PATH = 'yolov8n.pt' # Fast nano model using ByteTrack automatically
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024 # 50 MB max upload
