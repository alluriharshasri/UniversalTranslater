// Get DOM elements
const inputText = document.getElementById('input-text');
const outputText = document.getElementById('output-text');
const sourceLang = document.getElementById('source-lang');
const targetLang = document.getElementById('target-lang');
const translateBtn = document.getElementById('translate-btn');
const btnText = document.getElementById('btn-text');
const btnLoader = document.getElementById('btn-loader');
const errorMessage = document.getElementById('error-message');

// Function to show error message
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.style.display = 'block';
    setTimeout(() => {
        errorMessage.style.display = 'none';
    }, 5000);
}

// Function to hide error message
function hideError() {
    errorMessage.style.display = 'none';
}

// Function to handle translation
async function handleTranslate() {
    const text = inputText.value.trim();
    const source = sourceLang.value;
    const target = targetLang.value;
    
    // Validate input
    if (!text) {
        showError('Please enter some text to translate.');
        return;
    }
    
    if (source === target) {
        outputText.value = text;
        return;
    }
    
    // Show loading state
    translateBtn.disabled = true;
    btnText.style.display = 'none';
    btnLoader.style.display = 'block';
    outputText.value = 'Translating...';
    hideError();
    
    try {
        // Make API request
        const response = await fetch('/translate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                input_text: text,
                source_lang: source,
                target_lang: target
            })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Translation failed');
        }
        
        // Display translation
        outputText.value = data.translation;
        
    } catch (error) {
        console.error('Translation error:', error);
        showError(error.message || 'Failed to translate. Please try again.');
        outputText.value = '';
    } finally {
        // Reset loading state
        translateBtn.disabled = false;
        btnText.style.display = 'inline';
        btnLoader.style.display = 'none';
    }
}

// Event listeners
translateBtn.addEventListener('click', handleTranslate);

// Allow Enter key to trigger translation (Ctrl+Enter in textarea)
inputText.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
        handleTranslate();
    }
});

// Clear output when input changes
inputText.addEventListener('input', () => {
    if (outputText.value && outputText.value !== 'Translating...') {
        outputText.value = '';
    }
});

// Clear output when language selection changes
sourceLang.addEventListener('change', () => {
    if (outputText.value && outputText.value !== 'Translating...') {
        outputText.value = '';
    }
});

targetLang.addEventListener('change', () => {
    if (outputText.value && outputText.value !== 'Translating...') {
        outputText.value = '';
    }
});
