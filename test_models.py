import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GOOGLE_API_KEY")

if not api_key:
    print("GOOGLE_API_KEY NOT FOUND")
else:
    genai.configure(api_key=api_key)
    try:
        models = genai.list_models()
        model_names = [m.name for m in models if 'generateContent' in m.supported_generation_methods]
        with open("model_names.txt", "w") as f:
            f.write("\n".join(model_names))
        print("Model names written to model_names.txt")
    except Exception as e:
        print(f"Error: {e}")
