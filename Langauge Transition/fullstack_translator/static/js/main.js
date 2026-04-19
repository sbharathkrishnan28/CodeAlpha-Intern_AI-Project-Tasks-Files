const languages = {
    "en-GB": "English", "es-ES": "Spanish", "fr-FR": "French", "de-DE": "German",
    "it-IT": "Italian", "pt-PT": "Portuguese", "ru-RU": "Russian", "ja-JP": "Japanese",
    "zh-CN": "Chinese", "ar-SA": "Arabic", "hi-IN": "Hindi", "ta-IN": "Tamil",
    "ml-IN": "Malayalam", "te-IN": "Telugu", "ur-PK": "Urdu", "tr-TR": "Turkish"
};

const sourceLangSelect = document.getElementById('source-lang');
const targetLangSelect = document.getElementById('target-lang');
const sourceText = document.getElementById('source-text');
const targetText = document.getElementById('target-text');
const translateBtn = document.getElementById('translate-btn');
const charCount = document.getElementById('char-count');
const exchangeBtn = document.getElementById('exchange-btn');
const toast = document.getElementById('toast');
const historyList = document.getElementById('history-list');
const refreshHistoryBtn = document.getElementById('refresh-history-btn');
const audioPlayer = document.getElementById('tts-player');

function populateDropdowns() {
    Object.entries(languages).forEach(([code, name]) => {
        const srcOpt = new Option(name, code);
        const tgtOpt = new Option(name, code);
        if (code === 'en-GB') srcOpt.selected = true;
        if (code === 'ta-IN') tgtOpt.selected = true;
        sourceLangSelect.add(srcOpt);
        targetLangSelect.add(tgtOpt);
    });
}

function showToast(message) {
    toast.textContent = message;
    toast.classList.add('show');
    setTimeout(() => toast.classList.remove('show'), 3000);
}

// History Feature Update
async function loadHistory() {
    refreshHistoryBtn.innerHTML = '<i class="fa-solid fa-circle-notch fa-spin"></i> Loading...';
    try {
        const history = await api.getHistory();
        historyList.innerHTML = '';
        if(history.length === 0) {
            historyList.innerHTML = '<p style="color:#94a3b8; padding:1rem;">No history found...</p>';
        }
        
        history.forEach(item => {
            const div = document.createElement('div');
            div.className = 'history-item';
            div.innerHTML = `
                <div class="h-lang-pair">${languages[item.source_language]} ➔ ${languages[item.target_language]}</div>
                <div class="h-text">${item.source_text}</div>
                <div class="h-trans">${item.translated_text}</div>
            `;
            // Click to load history to main view
            div.addEventListener('click', () => {
                sourceLangSelect.value = item.source_language;
                targetLangSelect.value = item.target_language;
                sourceText.value = item.source_text;
                targetText.value = item.translated_text;
                document.documentElement.scrollTop = 0; // scroll to top
            });
            historyList.appendChild(div);
        });
    } catch(err) {
        showToast("Failed to load DB history.");
    }
    refreshHistoryBtn.innerHTML = '<i class="fa-solid fa-rotate-right"></i> Refresh';
}

async function performTranslation() {
    const text = sourceText.value.trim();
    if (!text) return;

    translateBtn.disabled = true;
    translateBtn.innerHTML = '<i class="fa-solid fa-circle-notch fa-spin"></i> Translating via Python...';
    
    try {
        const data = await api.translate(text, sourceLangSelect.value, targetLangSelect.value);
        if(data.translated_text) {
            targetText.value = data.translated_text;
            loadHistory(); // update sidebar
            
            // Automatically fetch and play text-to-speech for the new translation
            const targetListenBtn = document.getElementById('listen-target');
            performTTS(targetListenBtn, targetText, targetLangSelect);
        } else {
            showToast("Server returned an error.");
        }
    } catch (e) {
        showToast("Backend Server Network Error!");
    } finally {
        translateBtn.disabled = false;
        translateBtn.innerHTML = '<span>Translate via Python</span> <i class="fa-solid fa-bolt"></i>';
    }
}

// Server-Side Audio Implementation (gTTS)
async function performTTS(elementBtn, textElement, langSelectElement) {
    const text = textElement.value.trim();
    if (!text) {
        showToast("Nothing to read!");
        return;
    }

    elementBtn.classList.add('loading');
    
    try {
        // Fetch audio file from Python Backend
        const audioUrl = await api.synthesizeVoice(text, langSelectElement.value);
        if (audioUrl) {
            // Load and Play generated MP3
            audioPlayer.src = audioUrl;
            audioPlayer.play();
        } else {
            showToast("Failed to generate voice via server.");
        }
    } catch(e) {
        showToast("Server TTS Error");
    } finally {
        elementBtn.classList.remove('loading');
    }
}

// Event Listeners
document.addEventListener('DOMContentLoaded', () => {
    populateDropdowns();
    loadHistory();

    translateBtn.addEventListener('click', performTranslation);
    refreshHistoryBtn.addEventListener('click', loadHistory);

    exchangeBtn.addEventListener('click', () => {
        [sourceLangSelect.value, targetLangSelect.value] = [targetLangSelect.value, sourceLangSelect.value];
        [sourceText.value, targetText.value] = [targetText.value, sourceText.value];
    });

    document.getElementById('copy-source').addEventListener('click', () => {
        navigator.clipboard.writeText(sourceText.value);
        showToast("Copied Source Text!");
    });

    document.getElementById('copy-target').addEventListener('click', () => {
        navigator.clipboard.writeText(targetText.value);
        showToast("Copied Translation!");
    });
    
    // Wire TTS Buttons to python server logic
    document.getElementById('listen-source').addEventListener('click', function() { 
        performTTS(this, sourceText, sourceLangSelect); 
    });
    document.getElementById('listen-target').addEventListener('click', function() { 
        performTTS(this, targetText, targetLangSelect); 
    });
});
