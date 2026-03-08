from dotenv import load_dotenv
import os
import streamlit as st
import cv2
import numpy as np
from PIL import Image
from utils import enhance_image, extract_text
import google.generativeai as genai

# Load API key from .env
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

# Configure Gemini API
genai.configure(api_key=api_key)

# Streamlit UI
st.title("📝 Scribble to Digital")
st.write("Convert messy handwritten notes into clean text & to-do lists")

uploaded_file = st.file_uploader("Upload notes image", type=["jpg", "png", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    img_array = np.array(image)

    # Enhance image
    enhanced = enhance_image(img_array)
    st.image(enhanced, caption="Enhanced Image", use_column_width=True)

    # OCR extraction
    with st.spinner("🔍 Extracting text with OCR..."):
        raw_text = extract_text(enhanced)

    st.subheader("📄 Raw OCR Text")
    st.text(raw_text)

    # Convert to digital notes
    if st.button("✨ Convert to Digital"):
        with st.spinner("🤖 Processing with AI..."):

            prompt = f"""
Clean this OCR text, correct spelling using context,
and extract to-do tasks separately.

OCR Text:
{raw_text}

Output format:

Clean Notes:
- ...

To-Do List:
- ...
"""

            model = genai.GenerativeModel("gemini-2.5-flash")
            response = model.generate_content(prompt)

            result = response.text
            clean_result = result.strip()

            st.subheader("✅ Digital Output")

            # Display result
            st.text_area("Digital Notes", clean_result, height=200)

            # Download button
            st.download_button(
                label="⬇ Download Notes",
                data=clean_result,
                file_name="digital_notes.txt",
                mime="text/plain"
            )