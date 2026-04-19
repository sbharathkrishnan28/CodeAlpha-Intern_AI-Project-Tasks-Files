import cv2
from src.tracking.lost_and_found import lost_and_found_system

def draw_tracking_info(frame, result):
    # Ultralytics results.boxes.id handles the tracking ID
    if result.boxes.id is not None:
        boxes = result.boxes.xyxy.cpu().numpy().astype(int)
        ids = result.boxes.id.cpu().numpy().astype(int)
        cls = result.boxes.cls.cpu().numpy().astype(int)

        for box, track_id, class_id in zip(boxes, ids, cls):
            x1, y1, x2, y2 = box
            
            # class_id 0 is 'person' in COCO dataset (used by YOLOv8)
            if class_id == 0:
                lost_and_found_system.register_appearance(track_id)
            
            # Check if this is a lost person we are looking for
            is_target = lost_and_found_system.is_target(track_id)

            color = (0, 0, 255) if is_target else (0, 255, 0)
            label = "TARGET FOUND" if is_target else f"ID: {track_id}"
            if class_id == 0:
                label += " (Person)"

            # Draw bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            # Draw label
            cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    return frame

def draw_stats(frame):
    stats = lost_and_found_system.get_summary()
    text = f"Total Unique People Seen: {stats['total_unique_people']}"
    cv2.putText(frame, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)
    return frame
