# list_models.py
import sys
import google.generativeai as genai

# Configure your API key
genai.configure(api_key="YOUR_API_KEY_HERE")  # Replace with your actual API key

print("Listing all available models...\n")

try:
    # Loop through all models available in the API
    for m in genai.list_models():
        print(f"Name: {m.name}")
        print(f"Methods: {m.supported_generation_methods}\n")
except Exception as e:
    # Print errors to stderr and exit
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)