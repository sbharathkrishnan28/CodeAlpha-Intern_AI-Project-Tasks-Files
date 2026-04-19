# AI FAQ Assistant

This is a full-stack, modular architecture for an NLP-powered FAQ Chatbot. 

It uses NLTK for text preprocessing and Scikit-learn (TF-IDF & Cosine Similarity) to match user queries with the most relevant FAQ.

## Architecture Structure

- `/backend`: Flask API handling requests, routing, and housing the core NLP/matching engines and datasets.
- `/frontend`: Responsive, immersive single-page HTML/CSS/JS web application to query the backend.
- `/tests`: Basic sanity tests for NLP and Matching logic.

## Setup Instructions

### 1. Requirements

Ensure you have Python 3 installed. If you want to run this in an isolated environment, configure a Python virtual environment:
```powershell
python -m venv venv
.\venv\Scripts\activate
```

### 2. Install Dependencies

Install the required Python modules from the backend directory:
```powershell
pip install -r backend/requirements.txt
```

### 3. Run the Backend

To start the Flask server locally:
```powershell
python backend/app.py
```
*Note: This will download NLTK datasets on its first run.*

### 4. Open the Interface

Simply double click on `frontend/index.html` or run it via Live Server/HTTP Server and ask a question!
