# 🎯 AI-Powered Object Detection & Tracking System

An advanced, real-time web application for object detection, unique identity tracking, and "Lost & Found" person identification. This project leverages **YOLOv8** for state-of-the-art computer vision and **Flask** for a high-performance, modular web dashboard.

---

## 🚀 Key Features

- **Real-time Video Tracking**: Process live webcam feeds or uploaded videos with persistent ID tracking using the ByteTrack algorithm.
- **Intelligent Image Detection**: Upload static images to detect 80+ object classes with instant visual feedback and confidence scores.
- **"Lost & Found" System**: Mark specific Track IDs as "Targets" (e.g., a lost person). The system will highlight them in **RED** and alert you when they appear in the stream.
- **Modular Architecture**: Clean separation between AI logic, web routing, and frontend components for easy scalability.
- **Modern Premium UI**: Sleek dark-mode dashboard with glassmorphism effects, live stats, and responsive design.

---

## 📂 Project Structure

```text
task 4/
├── app/                    # Flask Application Logic
│   ├── routes.py           # API Endpoints (Lazy-loaded models)
│   ├── __init__.py         # App Factory
│   └── extensions.py       # Flask Extensions
├── config/                 # Configuration Settings
│   └── settings.py         # Paths & Global Config
├── src/                    # Core AI & Utils Logic
│   ├── detection/          # YOLOv8 Detection Wrappers
│   │   ├── detector.py     # ObjectDetector Class
│   │   └── models.py       # Lazy Singleton Model Loader
│   ├── tracking/           # Object Tracking Systems
│   │   ├── tracker.py      # ByteTrack Integration
│   │   └── lost_and_found.py # ID Memory & Target Logic
│   └── utils/              # Helper Scripts
│       ├── drawing_utils.py# OpenCV Visualization Logic
│       └── video_utils.py  # Video I/O Management
├── static/                 # Web Assets
│   ├── css/                # Polished Stylings
│   ├── js/                 # Dashboard Interactivity (AJAX)
│   ├── uploads/            # Temporary storage for inputs
│   └── processed/          # Annotated output images
├── templates/              # HTML Templates (Jinja2)
│   ├── base.html           # Layout Skeleton
│   └── index.html          # Interactive Dashboard
├── requirements.txt        # Project Dependencies
├── run.py                  # Main Entry Point
└── README.md               # Documentation
```

---

## 🛠️ Implementation Details

### **1. AI Core (YOLOv8 & Tracking)**
- **Model**: Uses `ultralytics` YOLOv8 (Nano version for real-time performance).
- **Tracking**: Implements `model.track()` with `persist=True`, utilising **ByteTrack**. This ensures that even if a person is momentarily occluded, they retain their unique integer ID when they reappear.
- **Lazy Loading**: To prevent the server from hanging during startup (especially when downloading weights), the AI models are loaded as **Singletons** only when the first request is made.

### **2. Backend (Flask)**
- **Blueprints**: The app uses a modular structure to avoid circular dependencies.
- **Asynchronous Streaming**: Video feeds are served using `multipart/x-mixed-replace`, allowing the browser to render frames in real-time as they are processed by the worker thread.
- **Base64 Integration**: Static image detection results are returned as Base64 strings for instant UI rendering without page reloads.

### **3. Frontend (Modern WebTech)**
- **Dynamic Tabs**: Seamlessly switch between Video Tracking and Image Detection modes.
- **Real-time Stats**: Counters for total objects and specific "Person" detections update dynamically using JavaScript animations.
- **Responsive Layout**: CSS Grid/Flexbox ensure the dashboard looks great on desktop and tablets.

---

## ⚙️ Installation & Usage

### 1. Requirements
Ensure you have **Python 3.10+** (Optimized for 3.13) installed.

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Application
```bash
python run.py
```

### 4. Access the Dashboard
Open your resident browser at:
**`http://127.0.0.1:5000`**

---

## 📋 Task Progress
- [x] Set up real-time video input (Webcam/File).
- [x] Integrate YOLOv8 Pre-trained Model.
- [x] Implement Frame Processing & Bounding Boxes.
- [x] Apply Object Tracking (ByteTrack).
- [x] Build Web-based dashboard with stats and Image Detection mode.
