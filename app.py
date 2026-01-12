import streamlit as st
from google import genai
from PIL import Image
import os

# --- 1. SETUP ---
API_KEY = "AIzaSyD5zfY0Cm-twdtesZ9dFg7RL9bVNquaQcI"

# Creating the client for the new 2.5 model
client = genai.Client(api_key=API_KEY)

# --- 2. RESEARCH DATA ---
expert_report = "Right lower lobe consolidation consistent with pneumonia."
socratic_hint = "Look at the right heart border. Is it sharp like the left, or is it blurry?"

# --- 3. THE APP INTERFACE ---
st.set_page_config(page_title="Radiology Trainer", layout="wide")
st.title("🩺 Radiology Socratic Trainer (v2.5)")

col1, col2 = st.columns([1, 1])

with col1:
    img_path = os.path.join("images", "case1.jpg")
    if os.path.exists(img_path):
        st.image(Image.open(img_path), use_container_width=True)
    else:
        st.error(f"Image not found at {img_path}")

with col2:
    st.subheader("Student Findings")
    student_input = st.text_area("Analyze the image and type your report:", height=300)
    
    if st.button("Evaluate My Work"):
        if not student_input:
            st.warning("Please type your findings first.")
        else:
            # We explicitly tell the 2.5 model to use its thinking capabilities
            prompt = f"""
            You are a Senior Radiologist. 
            EXPERT DATA: {expert_report}
            STUDENT DATA: {student_input}
            
            DIRECTIONS:
            1. Compare the student data to the expert data.
            2. If the student missed the pneumonia, give ONLY this hint: {socratic_hint}
            3. Be encouraging but don't give the answer away.
            """
            
            try:
                # Using the EXACT name your terminal showed: gemini-2.5-flash
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=prompt
                )
                st.info(response.text)
            except Exception as e:
                st.error(f"AI Connection Error: {e}")
