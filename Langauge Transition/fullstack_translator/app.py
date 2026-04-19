from flask import Flask, request, jsonify, render_template
from core.database import init_db, save_translation, get_recent_translations
from core.translator import translate_text
from core.tts import generate_audio
import os

app = Flask(__name__)

# Initialize database on startup
init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/translate', methods=['POST'])
def api_translate():
    data = request.json
    text = data.get('text', '')
    src = data.get('source_lang', 'en-GB')
    tgt = data.get('target_lang', 'es-ES')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
        
    translated = translate_text(text, src, tgt)
    save_translation(src, tgt, text, translated)
    
    return jsonify({
        'original_text': text,
        'translated_text': translated,
        'source_lang': src,
        'target_lang': tgt
    })

@app.route('/api/tts', methods=['POST'])
def api_tts():
    """Generates server-side audio and returns the URL to play."""
    data = request.json
    text = data.get('text', '')
    lang = data.get('lang', 'en-GB')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
        
    audio_url = generate_audio(text, lang)
    
    if not audio_url:
        return jsonify({'error': 'Audio generation failed'}), 500
        
    return jsonify({'audio_url': audio_url})

@app.route('/api/history', methods=['GET'])
def api_history():
    history = get_recent_translations(limit=15)
    return jsonify({'history': history})

if __name__ == '__main__':
    # Ensure directories exist
    os.makedirs(os.path.join('static', 'audio'), exist_ok=True)
    app.run(debug=True, port=5000)
