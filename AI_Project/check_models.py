import google.generativeai as genai

# Paste your API Key between the quotes below
api_key = "AIzaSyCu5Ux9ol71rq4TRXEPicwaifEcDFj4mWg" 

genai.configure(api_key=api_key)

print("Checking available models...")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(m.name)
except Exception as e:
    print(f"Error: {e}")