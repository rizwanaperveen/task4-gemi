import streamlit as st
import os
import sys
from io import BytesIO
import PyPDF2

# Add the project directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))

from extractor import extract_text
from summarizer_bot import summarize_text, extract_concepts, generate_quiz
from prompts import (
    SUMMARIZE_PROMPT,
    CONCEPT_EXTRACTION_PROMPT,
    MCQ_QUIZ_PROMPT,
    SHORT_ANSWER_QUIZ_PROMPT
)

st.set_page_config(layout="wide")
st.title("📄 AI-Powered Document Assistant (Gemini)")

# File Uploader
uploaded_file = st.sidebar.file_uploader(
    "Upload a document", type=["pdf", "txt"]
)

extracted_text = ""
file_type = None

if uploaded_file:
    file_extension = uploaded_file.name.split(".")[-1].lower()

    # Determine file type
    if file_extension == "pdf":
        file_type = "pdf"
    elif file_extension == "txt":
        file_type = "text"
    else:
        st.sidebar.error("Unsupported file type.")

    if file_type:
        # To handle different file types, we need to save the uploaded file
        # temporarily or pass its content appropriately to the extractor.
        # For simplicity, we'll read content directly for now.
        # For image/PDF, a temporary file might be needed if extractor can't
        # handle BytesIO directly.

        # For text and PDF, BytesIO can be passed
        if file_type == "text":
            extracted_text = uploaded_file.read().decode("utf-8")
        elif file_type == "pdf":
            # PyPDF2 expects a file-like object
            extracted_text = extract_text(BytesIO(uploaded_file.read()), "pdf")
            # For pytesseract, it's often easier to save and then read.
            # This is a simplification; a more robust solution would handle temp files

        if extracted_text:
            st.subheader("Extracted Text")
            st.expander("View Extracted Text", expanded=False).write(extracted_text)
        else:
            st.error("Could not extract text from the document.")

# Main content area - AI functionalities
if extracted_text:
    st.sidebar.subheader("AI Actions")
    action = st.sidebar.radio(
        "Choose an action:",
        ("Summarize", "Extract Concepts", "Generate Quiz")
    )

    if action == "Summarize":
        st.subheader("Summarization")
        if st.button("Generate Summary"):
            with st.spinner("Generating summary..."):
                summary = summarize_text(extracted_text, SUMMARIZE_PROMPT)
                st.write(summary)

    elif action == "Extract Concepts":
        st.subheader("Concept Extraction")
        if st.button("Extract Concepts"):
            with st.spinner("Extracting concepts..."):
                concepts = extract_concepts(extracted_text, CONCEPT_EXTRACTION_PROMPT)
                st.write(concepts)

    elif action == "Generate Quiz":
        st.subheader("Quiz Generation")
        quiz_type = st.selectbox(
            "Select Quiz Type:",
            ("Multiple Choice", "Short Answer")
        )
        num_questions = st.number_input("Number of Questions:", min_value=1, value=3)

        if st.button("Generate Quiz"):
            with st.spinner(f"Generating {quiz_type} quiz..."):
                prompt = ""
                if quiz_type == "Multiple Choice":
                    prompt = MCQ_QUIZ_PROMPT.format(num_questions=num_questions)
                elif quiz_type == "Short Answer":
                    prompt = SHORT_ANSWER_QUIZ_PROMPT.format(num_questions=num_questions)
                
                quiz_output = generate_quiz(extracted_text, quiz_type, prompt)
                st.write(quiz_output)
else:
    st.info("Upload a document (PDF, Text) to get started!")

# NOTE: For image extraction, ensure Tesseract OCR is installed on your system
# and its path is correctly configured for pytesseract.
# For example: pytesseract.pytesseract.tesseract_cmd = r'<full_path_to_tesseract.exe>'
# You might also need to install poppler for PDF processing on some systems for PyPDF2 to work correctly.
