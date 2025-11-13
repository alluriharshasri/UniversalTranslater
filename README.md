# 🌐 Universal Translator

A web application that translates text between any two languages using Google Gemini AI API.

## ✨ Features

- **Multi-language Support**: Translate between 16+ languages including English, Hindi, Spanish, French, German, Japanese, Chinese, and more
- **Clean UI**: Responsive and modern interface with gradient design
- **AI-Powered**: Uses Google's Gemini Pro model for accurate translations
- **Real-time Translation**: Instant results with loading indicators
- **Error Handling**: Graceful error messages and input validation

## 🛠️ Tech Stack

- **Frontend**: HTML, CSS, JavaScript
- **Backend**: Python (Flask)
- **API**: Google Gemini API (gemini-pro model)

## 📋 Prerequisites

- Python 3.8 or higher
- Google Gemini API Key

## 🚀 Setup Instructions

### 1. Get Your Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com)
2. Click "Get API Key"
3. Create or select a project
4. Copy the generated API key

### 2. Install Dependencies

Open PowerShell and navigate to the project directory:

```powershell
cd "c:\Users\harsh\OneDrive\Desktop\Universal_Translater"
```

Create a virtual environment:

```powershell
python -m venv venv
```

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Install required packages:

```powershell
pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file in the project root:

```powershell
cp .env.example .env
```

Edit `.env` and add your API key:

```
GOOGLE_API_KEY=your_actual_api_key_here
```

Or set it directly in PowerShell:

```powershell
$env:GOOGLE_API_KEY="your_actual_api_key_here"
```

### 4. Run the Application

```powershell
python app.py
```

The app will start at `http://localhost:5000`

## 📖 Usage

1. Open your browser and go to `http://localhost:5000`
2. Select the **source language** (From)
3. Type or paste your text in the input box
4. Select the **target language** (To)
5. Click the **✨ Translate** button
6. View the translated text in the output box

### Keyboard Shortcut

- Press `Ctrl + Enter` in the input box to translate

## 📁 Project Structure

```
Universal_Translater/
├── app.py                 # Flask backend
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment variables
├── .gitignore            # Git ignore file
├── README.md             # This file
├── templates/
│   └── index.html        # Main HTML page
└── static/
    ├── style.css         # Styling
    └── script.js         # Frontend logic
```

## 🎨 Supported Languages

- English
- Hindi
- Spanish
- French
- German
- Japanese
- Chinese
- Arabic
- Russian
- Portuguese
- Italian
- Korean
- Dutch
- Turkish
- Swedish
- Polish

## 🔧 API Endpoints

### `GET /`
Serves the main HTML page

### `POST /translate`
Handles translation requests

**Request Body:**
```json
{
  "input_text": "Hello, how are you?",
  "source_lang": "English",
  "target_lang": "Spanish"
}
```

**Response:**
```json
{
  "translation": "Hola, ¿cómo estás?"
}
```

## 🐛 Troubleshooting

### API Key Not Set
If you see "API key not configured", make sure:
- The `.env` file exists with `GOOGLE_API_KEY=your_key`
- Or the environment variable is set in your shell
- Restart the Flask app after setting the key

### Module Not Found
Make sure you've installed all dependencies:
```powershell
pip install -r requirements.txt
```

### Port Already in Use
If port 5000 is busy, change it in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

## 📝 Notes

- The app uses the **gemini-pro** model which is optimized for text generation
- Translation quality depends on the Gemini API
- Keep your API key secret and never commit it to version control

## 🌟 Future Enhancements

- Add language auto-detection
- Support for file uploads
- Translation history
- Audio pronunciation
- More language options

## 📄 License

This project is open source and available for educational purposes.

---

Made with ❤️ using Flask and Google Gemini AI
