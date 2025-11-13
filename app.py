import os
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# Configure Gemini API
API_KEY = os.environ.get('GOOGLE_API_KEY')
if not API_KEY:
    print("Warning: GOOGLE_API_KEY environment variable not set!")
else:
    genai.configure(api_key=API_KEY)

@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')

@app.route('/translate', methods=['POST'])
def translate():
    """Handle translation requests"""
    try:
        # Get data from request
        data = request.get_json()
        input_text = data.get('input_text', '').strip()
        source_lang = data.get('source_lang', '')
        target_lang = data.get('target_lang', '')
        
        # Validate input
        if not input_text:
            return jsonify({'error': 'Input text is required'}), 400
        
        if not source_lang or not target_lang:
            return jsonify({'error': 'Source and target languages are required'}), 400
        
        if source_lang == target_lang:
            return jsonify({'translation': input_text})
        
        # Check if API key is configured
        if not API_KEY:
            return jsonify({'error': 'API key not configured. Please set GOOGLE_API_KEY environment variable.'}), 500
        
        # Create the prompt for Gemini
        prompt = f"""Translate the following text from {source_lang} to {target_lang}:
{input_text}

Rules:
- Keep tone and meaning natural.
- Output only the translated text.
- Do not add any explanations or notes."""
        
        # Use Gemini API for translation
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)
        
        # Extract translated text
        translated_text = response.text.strip()
        
        return jsonify({'translation': translated_text})
    
    except Exception as e:
        print(f"Error during translation: {str(e)}")
        return jsonify({'error': f'Translation failed: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
