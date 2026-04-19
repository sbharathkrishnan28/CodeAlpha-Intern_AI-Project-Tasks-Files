# CodeAlpha AI Internship - Project Tasks

![Banner](https://img.shields.io/badge/Internship-CodeAlpha-blue?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-green?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)

Welcome to my **CodeAlpha AI Internship** project repository! This repository contains three robust Artificial Intelligence solutions, ranging from Natural Language Processing to Real-Time Computer Vision.

---

## 🚀 Projects Overview

### 1. 🤖 AI FAQ Chatbot (Task 1)
An intelligent, modular FAQ assistant designed to parse user queries and match them with the most relevant answers using Natural Language Processing.
- **Core Technology**: Python, Flask, NLTK, Scikit-learn (TF-IDF, Cosine Similarity).
- **Key Features**: 
  - Tokenization, stop-word removal, and lemmatization.
  - Efficient similarity matching for fast response times.
  - Immersive, single-page web interface.
- **Location**: [`/ChatBot FAQ's`](./ChatBot%20FAQ's)

### 2. 🌐 Language Transition & TTS (Task 2)
A full-stack multilingual translator that integrates language translation with high-quality Text-to-Speech (TTS) capabilities and historical tracking.
- **Core Technology**: Flask, SQLite, Google TTS (gTTS), Python.
- **Key Features**: 
  - Real-time translation supporting Tamil, Malayalam, Telugu, Urdu, and more.
  - Server-side audio generation for seamless playback.
  - Persistent history tracking using an SQLite database.
- **Location**: [`/Langauge Transition`](./Langauge%20Transition)

### 3. 👁️ Real-Time Object Detection & Tracking (Task 3)
A state-of-the-art computer vision system for detecting and tracking multiple objects in real-time with a specialized "Lost & Found" identity memory.
- **Core Technology**: YOLOv8 (Ultralytics), OpenCV, ByteTrack, Flask.
- **Key Features**: 
  - Persistent unique ID assignment for objects across video frames.
  - Visual alerts and red-highlighting for "target" IDs (Lost Person tracking).
  - Dual-mode dashboard supporting live webcam feeds and static image uploads.
- **Location**: [`/Object Detecition and Tracking`](./Object%20Detecition%20and%20Tracking)

---

## 🛠️ Global Setup & Installation

To run any of the projects locally, follow these steps:

### 1. Clone the Repository
```bash
git clone https://github.com/sbharathkrishnan28/CodeAlpha-Intern_AI-Project-Tasks-Files.git
cd CodeAlpha-Intern_AI-Project-Tasks-Files
```

### 2. Configure Environment
We recommend using a virtual environment:
```bash
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 3. Install Dependencies
Each project folder contains its own `requirements.txt`. You can install all necessary packages globally or per project:
```bash
# Example for Object Detection:
pip install -r "Object Detecition and Tracking/requirements.txt"
```

---

## ✍️ Internship Details
- **Organization**: CodeAlpha
- **Role**: AI Intern
- **Tasks**: NLP Chatbot, Language Translation, and Computer Vision Tracking.

---

## 📜 License
This repository is for educational purposes as part of the CodeAlpha Internship Program.

---
*Created by [sbharathkrishnan28](https://github.com/sbharathkrishnan28)*
