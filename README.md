📝 Scribble to Digital

Messy handwritten notes → Clean digital text + To-Do list

Scribble to Digital is an AI-powered application that converts messy handwritten notes into clean, readable digital text and structured to-do lists using OCR and Google Gemini AI.

---

🚀 Features

- 📸 Upload handwritten notes as an image
- 🧠 Image enhancement using OpenCV
- 🔍 OCR text extraction using Pytesseract
- 🤖 AI-based text correction using Google Gemini
- 📋 Automatic To-Do list extraction
- ⬇ Download cleaned notes

---

🔧 Tech Stack

- Python
- Streamlit
- OpenCV
- Pytesseract
- Google Generative AI (Gemini)
- NumPy
- Pillow
- python-dotenv

-----
📂 Project Structure

scribble_to_digital/
│
├── app.py                        # Main Streamlit application
├── utils.py                      # Image enhancement and OCR helper functions
├── requirements.txt              # Python dependencies
├── README.md                     # Project documentation
├── .gitignore                    # Git ignored files
├── .env                          # Environment variable file
│
├── model_list.py                 # Lists available Gemini models
├── test_gemini.py                # Tests Gemini API connection
├── find_working_model.py         # Script to find available Gemini models
├── find_working_model_robust.py  # Improved script for robust model detection
 -----

📦 Installation

Install required dependencies:

pip install -r requirements.txt

---

⚙️ Install Tesseract OCR

Windows

Download from:
https://github.com/UB-Mannheim/tesseract/wiki

Mac

brew install tesseract

Linux

sudo apt install tesseract-ocr

---

🔑 Set Google Gemini API Key

This project uses Google Gemini API.
Before running the scripts, you must set your API key.

1️⃣ Create a ".env" file

Create a file named ".env" in the project folder and add:

GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY

---

2️⃣ Scripts that use the API key

The following scripts load the API key from the ".env" file:

- app.py – Main Streamlit application
- model_list.py – Lists available Gemini models
- test_gemini.py – Tests the Gemini API connection

These scripts use the following code to load the API key:

from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

---

▶️ Run the Application

python -m streamlit run app.py

The app will open in your browser:

http://localhost:8501

---

🧠 How It Works

1. Upload a messy handwritten notes image
2. The image is enhanced using OpenCV
3. OCR extracts raw text from the image
4. Gemini AI cleans and restructures the text
5. The app generates:
   - Clean Notes
   - To-Do List
6. Users can download the digital notes

---

🛠 File Description

app.py
Main Streamlit application containing the UI and workflow.

utils.py
Contains helper functions for:

- Image enhancement
- OCR text extraction

requirements.txt
List of required Python libraries.

---

📜 License

This project is created for learning and educational purposes.

---

Made with ❤️ using Python and AI.