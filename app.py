from flask import Flask, render_template, request, jsonify
from googletrans import Translator
import pyttsx3
import threading

app = Flask(__name__, template_folder='.', static_folder='.')
translator = Translator()

# Initialize text-to-speech
try:
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 0.9)
    voice_available = True
    print("✓ Voice engine ready")
except:
    voice_available = False
    print("⚠️ Voice not available")

# Languages dictionary
LANGUAGES = {
    'auto': '🌍 Auto Detect',
    'en': '🇺🇸 English',
    'hi': '🇮🇳 Hindi',
    'ur': '🇵🇰 Urdu',
    'es': '🇪🇸 Spanish',
    'fr': '🇫🇷 French',
    'de': '🇩🇪 German',
    'it': '🇮🇹 Italian',
    'pt': '🇵🇹 Portuguese',
    'ru': '🇷🇺 Russian',
    'ja': '🇯🇵 Japanese',
    'ko': '🇰🇷 Korean',
    'zh-cn': '🇨🇳 Chinese',
    'ar': '🇸🇦 Arabic',
    'bn': '🇧🇩 Bengali',
    'ta': '🇮🇳 Tamil',
    'te': '🇮🇳 Telugu',
    'mr': '🇮🇳 Marathi'
}

@app.route('/')
def index():
    return render_template('index.html', languages=LANGUAGES)

@app.route('/translate', methods=['POST'])
def translate():
    try:
        data = request.json
        text = data.get('text', '')
        source_lang = data.get('source', 'auto')
        target_lang = data.get('target', 'hi')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        # Translate
        if source_lang == 'auto':
            translation = translator.translate(text, dest=target_lang)
            detected = translation.src
        else:
            translation = translator.translate(text, src=source_lang, dest=target_lang)
            detected = source_lang
        
        return jsonify({
            'success': True,
            'translated': translation.text,
            'detected': detected
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/detect', methods=['POST'])
def detect():
    try:
        data = request.json
        text = data.get('text', '')
        if not text:
            return jsonify({'error': 'No text provided'}), 400

        detection = translator.detect(text)
        lang = getattr(detection, 'lang', None)
        if not lang:
            return jsonify({'error': 'Could not detect language'}), 500

        return jsonify({'success': True, 'detected': lang, 'name': LANGUAGES.get(lang, lang)})

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/speak', methods=['POST'])
def speak():
    try:
        data = request.json
        text = data.get('text', '')
        
        if text and voice_available:
            def speak_text():
                engine.say(text)
                engine.runAndWait()
            
            thread = threading.Thread(target=speak_text)
            thread.start()
            return jsonify({'success': True})
        
        return jsonify({'error': 'Voice not available'}), 400
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("="*50)
    print("🌐 TRANSLATION TOOL STARTED")
    print("📱 Open: http://localhost:5000")
    print("🚀 Press Ctrl+C to stop")
    print("="*50)
    app.run(debug=True, port=5000)