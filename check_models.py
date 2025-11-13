import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure API
API_KEY = os.environ.get('GOOGLE_API_KEY')
if not API_KEY:
    print("❌ Error: GOOGLE_API_KEY not found in environment variables")
    exit(1)

genai.configure(api_key=API_KEY)

print("🔍 Checking available models for your API key...\n")
print("=" * 60)

try:
    # List all available models
    models = genai.list_models()
    
    print("\n✅ Available Models:\n")
    
    generative_models = []
    for model in models:
        # Check if model supports generateContent
        if 'generateContent' in model.supported_generation_methods:
            generative_models.append(model.name)
            print(f"✓ {model.name}")
            print(f"  Description: {model.description}")
            print(f"  Methods: {', '.join(model.supported_generation_methods)}")
            print()
    
    if generative_models:
        print("=" * 60)
        print("\n🎯 Recommended model to use in app.py:")
        print(f"   {generative_models[0]}")
        print("\n💡 To use this model, update app.py line ~61:")
        print(f"   model = genai.GenerativeModel('{generative_models[0]}')")
    else:
        print("❌ No models found that support generateContent")
        
except Exception as e:
    print(f"❌ Error: {str(e)}")
    print("\nPossible issues:")
    print("1. Invalid API key")
    print("2. Network connectivity problem")
    print("3. API quota exceeded")
