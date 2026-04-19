// Handles all communication with the Python Flask Backend

const api = {
    // Translate Text via Python
    async translate(text, sourceLang, targetLang) {
        try {
            const response = await fetch('/api/translate', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ 
                    text: text, 
                    source_lang: sourceLang, 
                    target_lang: targetLang 
                })
            });
            const data = await response.json();
            return data;
        } catch (error) {
            console.error("API Translation Error:", error);
            throw error;
        }
    },

    // Fetch Audio URL for Text via gTTS on Python Server
    async synthesizeVoice(text, langCode) {
        try {
            const response = await fetch('/api/tts', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text, lang: langCode })
            });
            const data = await response.json();
            return data.audio_url; // Returns a path like /static/audio/...
        } catch (error) {
            console.error("API TTS Error:", error);
            throw error;
        }
    },

    // Get Database History
    async getHistory() {
        try {
            const response = await fetch('/api/history');
            const data = await response.json();
            return data.history;
        } catch (error) {
            console.error("History DB Fetch Error:", error);
            return [];
        }
    }
};
