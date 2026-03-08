# test gemini.py

import sys
import google.generativeai as genai

genai.configure(api_key="YOUR_API_KEY_HERE")  # Replace with your API key

try:
    # Read the working model
    with open("working_model.txt", "r") as f:
        model_name = f.read().strip()

    print(f"Testing model: {model_name}")

    # Example test: just print that model is ready
    # You can replace this with actual generation code
    output = f"Model {model_name} is ready to generate content."
    
    # Save the test output
    with open("test_results.txt", "w") as f:
        f.write(output)

    print("Test completed. Results saved in test_results.txt")

except FileNotFoundError:
    print("Error: working_model.txt not found. Run find_working_model.py first.")
    sys.exit(1)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)