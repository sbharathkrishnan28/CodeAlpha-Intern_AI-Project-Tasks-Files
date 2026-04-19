import os
import cv2
import base64
import numpy as np
from flask import render_template, request, Response, jsonify, current_app, Blueprint
from werkzeug.utils import secure_filename
from src.utils.video_utils import VideoStream
from src.utils.drawing_utils import draw_tracking_info, draw_stats
from src.tracking.lost_and_found import lost_and_found_system

# ── Lazy-loaded singletons (avoid blocking at import time) ──
_tracker = None
_detector = None

def get_tracker():
    global _tracker
    if _tracker is None:
        from src.tracking.tracker import ObjectTracker
        _tracker = ObjectTracker()
    return _tracker

def get_detector():
    global _detector
    if _detector is None:
        from src.detection.detector import ObjectDetector
        _detector = ObjectDetector()
    return _detector

main_bp = Blueprint('main', __name__)

# Global stream so we only run one
current_stream = None

def generate_frames():
    global current_stream
    if not current_stream:
        return

    tracker = get_tracker()

    while True:
        frame = current_stream.get_frame()
        if frame is None:
            break

        # Process frame — tracking
        result = tracker.track(frame)
        
        # draw info
        frame = draw_tracking_info(frame, result)
        frame = draw_stats(frame)

        # encode frame
        ret, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@main_bp.route('/start_stream', methods=['POST'])
def start_stream():
    global current_stream
    if current_stream:
        current_stream.release()
    
    source_type = request.form.get('source_type', 'webcam')
    
    if source_type == 'webcam':
        lost_and_found_system.detected_persons.clear()
        lost_and_found_system.target_id = None
        current_stream = VideoStream(0)
        return jsonify({"status": "success", "message": "Webcam started"})
        
    elif source_type == 'upload':
        if 'file' not in request.files:
            return jsonify({"status": "error", "message": "No file uploaded"}), 400
            
        file = request.files['file']
        if file.filename == '':
            return jsonify({"status": "error", "message": "Empty filename"}), 400
            
        filename = secure_filename(file.filename)
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        lost_and_found_system.detected_persons.clear()
        lost_and_found_system.target_id = None
        current_stream = VideoStream(filepath)
        return jsonify({"status": "success", "message": "File video started"})

@main_bp.route('/set_target', methods=['POST'])
def set_target():
    data = request.json
    target_id = data.get('target_id')
    try:
        if target_id is not None:
             lost_and_found_system.set_target_person(int(target_id))
        return jsonify({"status": "success", "target_id": lost_and_found_system.target_id})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

@main_bp.route('/stop_stream', methods=['POST'])
def stop_stream():
    global current_stream
    if current_stream:
        current_stream.release()
        current_stream = None
    return jsonify({"status": "success", "message": "Stream stopped"})

# ─────────────────────────────────────────────────────────
#  IMAGE DETECTION ENDPOINT
# ─────────────────────────────────────────────────────────
ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'bmp', 'webp'}

def _allowed_image(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_IMAGE_EXTENSIONS

@main_bp.route('/detect_image', methods=['POST'])
def detect_image():
    """
    Accepts an uploaded image, runs YOLOv8 detection, draws annotated
    bounding boxes, and returns a base64-encoded result image + stats JSON.
    """
    detector = get_detector()
    coco_names = detector.model.names

    if 'image' not in request.files:
        return jsonify({"status": "error", "message": "No image file provided"}), 400

    file = request.files['image']
    if file.filename == '' or not _allowed_image(file.filename):
        return jsonify({"status": "error", "message": "Invalid image file. Use png/jpg/jpeg/bmp/webp."}), 400

    # Read file bytes into OpenCV image
    file_bytes = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    if img is None:
        return jsonify({"status": "error", "message": "Could not decode the image"}), 400

    # Save original for reference
    filename = secure_filename(file.filename)
    orig_path = os.path.join(current_app.config['UPLOAD_FOLDER'], 'img_' + filename)
    cv2.imwrite(orig_path, img)

    # Run detection
    result = detector.detect(img)

    # Build detections list
    detections = []
    person_count = 0
    if result.boxes is not None and len(result.boxes):
        boxes = result.boxes.xyxy.cpu().numpy().astype(int)
        confs = result.boxes.conf.cpu().numpy()
        classes = result.boxes.cls.cpu().numpy().astype(int)

        for box, conf, cls_id in zip(boxes, confs, classes):
            x1, y1, x2, y2 = box
            label = coco_names.get(cls_id, f"class_{cls_id}")
            confidence = round(float(conf) * 100, 1)

            if cls_id == 0:
                person_count += 1
                color = (0, 255, 0)
            else:
                color = (255, 165, 0)

            # Draw bounding box
            cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)

            # Draw label background
            text = f"{label} {confidence}%"
            (tw, th), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 1)
            cv2.rectangle(img, (x1, y1 - th - 10), (x1 + tw + 4, y1), color, -1)
            cv2.putText(img, text, (x1 + 2, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)

            detections.append({
                "label": label,
                "confidence": confidence,
                "bbox": [int(x1), int(y1), int(x2), int(y2)]
            })

    # Save processed image
    processed_path = os.path.join(current_app.config['PROCESSED_FOLDER'], 'det_' + filename)
    cv2.imwrite(processed_path, img)

    # Convert annotated image to base64 for instant display
    _, buffer = cv2.imencode('.jpg', img, [cv2.IMWRITE_JPEG_QUALITY, 90])
    img_b64 = base64.b64encode(buffer).decode('utf-8')

    return jsonify({
        "status": "success",
        "image": f"data:image/jpeg;base64,{img_b64}",
        "total_objects": len(detections),
        "person_count": person_count,
        "detections": detections
    })
