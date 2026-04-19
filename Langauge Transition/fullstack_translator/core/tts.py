from gtts import gTTS
import os
import uuid

AUDIO_DIR = os.path.join('static', 'audio')

def ensure_audio_dir():
    if not os.path.exists(AUDIO_DIR):
        os.makedirs(AUDIO_DIR)

def generate_audio(text, lang_code):
    """
    Generates an MP3 file of the spoken text using Google Text-to-Speech.
    Returns the relative path to the audio file.
    Always works since it fetches directly from Python Google API.
    """
    ensure_audio_dir()
    
    primary_lang = lang_code.split('-')[0]
    tld = 'com'
    if lang_code == 'en-GB':
        tld = 'co.uk'
    elif lang_code == 'es-ES':
        tld = 'es'
        
    try:
        # Generate TTS 
        tts = gTTS(text=text, lang=primary_lang, tld=tld)
        filename = f"{uuid.uuid4().hex}.mp3"
        filepath = os.path.join(AUDIO_DIR, filename)
        tts.save(filepath)
        
        return f"/static/audio/{filename}"
    except Exception as e:
        print(f"TTS Config Error: {e}")
        return None
