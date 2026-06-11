// DOM Elements
const sourceLang = document.getElementById('sourceLang');
const targetLang = document.getElementById('targetLang');
const inputText = document.getElementById('inputText');
const outputText = document.getElementById('outputText');
const translateBtn = document.getElementById('translateBtn');
const swapBtn = document.getElementById('swapBtn');
const clearBtn = document.getElementById('clearBtn');
const copyBtn = document.getElementById('copyBtn');
const speakInputBtn = document.getElementById('speakInputBtn');
const speakOutputBtn = document.getElementById('speakOutputBtn');
const charCount = document.getElementById('charCount');
const outputCharCount = document.getElementById('outputCharCount');
const loading = document.getElementById('loading');

// Character counter
inputText.addEventListener('input', function() {
    const count = this.value.length;
    charCount.textContent = `${count} characters`;
});

// Translate function
async function translateText() {
    const text = inputText.value.trim();
    
    if (!text) {
        alert('Please enter some text to translate!');
        return;
    }
    
    // Show loading
    loading.classList.remove('hidden');
    translateBtn.disabled = true;
    
    try {
        const response = await fetch('/translate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                text: text,
                source: sourceLang.value,
                target: targetLang.value
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            outputText.value = data.translated;
            outputCharCount.textContent = `${data.translated.length} characters`;
            
            // Show detected language if auto
            if (sourceLang.value === 'auto' && data.detected) {
                const detectedLangName = sourceLang.options[sourceLang.selectedIndex]?.text;
                console.log(`Detected: ${data.detected}`);
            }
        } else {
            alert('Translation failed: ' + data.error);
        }
    } catch (error) {
        alert('Error: ' + error.message);
    } finally {
        loading.classList.add('hidden');
        translateBtn.disabled = false;
    }
}

// Swap languages
function swapLanguages() {
    const source = sourceLang.value;
    const target = targetLang.value;
    
    if (source !== 'auto') {
        sourceLang.value = target;
        targetLang.value = source;
        
        // Also swap text if both have content
        const input = inputText.value;
        const output = outputText.value;
        
        if (input && output) {
            inputText.value = output;
            outputText.value = input;
            charCount.textContent = `${output.length} characters`;
            outputCharCount.textContent = `${input.length} characters`;
        }
    } else {
        alert('Cannot swap when auto-detect is enabled!');
    }
}

// Clear all text
function clearAll() {
    inputText.value = '';
    outputText.value = '';
    charCount.textContent = '0 characters';
    outputCharCount.textContent = '0 characters';
}

// Copy translation
async function copyTranslation() {
    const text = outputText.value;
    if (text) {
        try {
            await navigator.clipboard.writeText(text);
            alert('✓ Translation copied to clipboard!');
        } catch (err) {
            alert('Failed to copy!');
        }
    } else {
        alert('Nothing to copy!');
    }
}

// Speak text
async function speakText(text, type) {
    if (!text) {
        alert('No text to read!');
        return;
    }
    
    try {
        const response = await fetch('/speak', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text: text })
        });
        
        const data = await response.json();
        if (!data.success) {
            alert('Voice not available!');
        }
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

// Event Listeners
translateBtn.addEventListener('click', translateText);
swapBtn.addEventListener('click', swapLanguages);
clearBtn.addEventListener('click', clearAll);
copyBtn.addEventListener('click', copyTranslation);

speakInputBtn.addEventListener('click', () => {
    speakText(inputText.value, 'input');
});

speakOutputBtn.addEventListener('click', () => {
    speakText(outputText.value, 'output');
});

// Enter key shortcut (Ctrl+Enter to translate)
inputText.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
        translateText();
    }
});

// Auto-translate on language change (optional)
targetLang.addEventListener('change', () => {
    if (inputText.value.trim()) {
        translateText();
    }
});

console.log('✓ Translation Tool Ready!');