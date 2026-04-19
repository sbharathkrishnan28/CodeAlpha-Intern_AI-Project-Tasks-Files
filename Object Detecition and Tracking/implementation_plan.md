# Real-Time Object Detection, Tracking & "Lost and Found" Project

This project will set up a real-time video object detection and tracking application. To meet your requirements for "upload", "more files and folders", and "person lost and finding", we will build a modular **Flask Web Application**.

## User Review Required

> [!IMPORTANT]
> Please review this structure. We will be using **YOLOv8** (which has state-of-the-art fast object detection) combined with its built-in robust fast tracker (**ByteTrack/BoT-SORT**) to track persons and objects. This creates an excellent base for a "Lost and Found" scenario, as each detected person is assigned a persistent unique ID throughout the video. 

> [!WARNING]
> Running YOLOv8 on video streams can be compute-intensive. If your machine does not have a dedicated GPU, we will use the `yolov8n.pt` (nano) model to ensure the real-time webcam and video feeds run smoothly without crashing.

## Proposed Changes

We will establish a modular directory structure with the following components:

### Project Architecture

#### [NEW] [requirements.txt](file:///d:/CodeAlpha%20Intern%20File/task%204/requirements.txt)
Will contain packages like `flask`, `opencv-python-headless`, `ultralytics` (for YOLOv8).

#### [NEW] [app.py](file:///d:/CodeAlpha%20Intern%20File/task%204/app.py)
The main entry point for the Flask web application. It will handle routing, file uploads, and serving video streams.

---

### Source Code (Processing Logic)

#### [NEW] [src/detector.py](file:///d:/CodeAlpha%20Intern%20File/task%204/src/detector.py)
Will contain the `ObjectDetector` class wrapping YOLOv8. It will handle frame-by-frame inference, drawing bounding boxes, labels, and tracking IDs using the Tracker.

#### [NEW] [src/video_stream.py](file:///d:/CodeAlpha%20Intern%20File/task%204/src/video_stream.py)
Will manage OpenCV `VideoCapture` streams, handling both live webcam feeds (device 0) and uploaded video files.

---

### Frontend

#### [NEW] [templates/index.html](file:///d:/CodeAlpha%20Intern%20File/task%204/templates/index.html)
The main dashboard where you can:
1. Start/Stop real-time webcam detection.
2. Upload a video file for tracking analysis.
3. View the live tracking output with bounding boxes and IDs.

#### [NEW] [static/css/style.css](file:///d:/CodeAlpha%20Intern%20File/task%204/static/css/style.css)
Modern UI styling for the web dashboard.

#### [NEW] [static/js/main.js](file:///d:/CodeAlpha%20Intern%20File/task%204/static/js/main.js)
Handles upload interactivity and UI state changes.

---

### Storage Directories
We will initialize the following folders automatically:
- `static/uploads/`: For temporarily storing user-uploaded video files.
- `models/`: To hold downloaded pre-trained models (e.g. `yolov8n.pt`).

## Open Questions

1. Do you want to process the video entirely and offer it as a download, or do you prefer to see the *live processed stream* on the webpage while the uploaded video is playing? (I will implement the live stream by default).
2. For "person lost and finding", tracking will assign unique IDs. Would you like a specific feature that counts the unique people detected in the uploaded video?

## Verification Plan

### Automated Tests
- N/A - we will rely on manual visual verification of the stream.

### Manual Verification
1. I will execute the Flask application.
2. We will load the UI in the browser.
3. We will verify that uploading a sample video successfully starts a processed stream showing unique IDs (Tracking) and Bounding Boxes (Detection).
4. We will verify webcam functionality.
