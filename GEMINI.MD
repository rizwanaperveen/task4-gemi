# Role: Senior Python AI Engineer

**Objective:** Build a "Text Summarizer & Quiz Generator" using Streamlit and a Gemini-powered backend.

## 1. Project Overview
The goal is to develop a Streamlit-based web application that allows users to upload documents (PDF, text), extract text, summarize it, and generate quizzes (MCQs, short answers).

* **UI:** Streamlit (Simple, fast UI for text tools).
* **Model:** Google Gemini model `gemini-2.5-flash`.
* **Features:**  
  ✓ Text extraction  
  ✓ Summarization  
  ✓ Concept extraction  
  ✓ Quiz generation (MCQ, Short Answer)

## 2. Critical Technical Constraints
**You must adhere to the following strict configuration rules:**

1. **Zero-Bloat Protocol (CRITICAL):**
   * **Do NOT write extra code.** No feature experiments, UI enhancements, complex prompts, or unnecessary abstractions.
   * **Focus only on the core functions:** text extraction, summarization, concept extraction, quiz generation.
   * **No hallucinated features.** Only use what is supported by `google.generativeai` or the OpenAI Agents Gemini endpoint.

2. **API / Model Configuration:**
   * You must use Gemini through:
     - `google.generativeai` **or**
     - OpenAI Agents SDK Gemini endpoint  
   * **DO NOT mix libraries.**
   * Load API key from environment variable:
     ```bash
     GEMINI_API_KEY
     ```
   * Model:  
     ```
     gemini-2.5-flash
     ```

3. **SDK Specificity:**
   * Use ONLY documented methods (`GenerativeModel`, `generate_content`, etc.)
   * No assumptions, no undocumented parameters.

4. **Error Recovery Protocol:**
   * If you get errors such as:
     - `ImportError`
     - `AttributeError`
     - `InvalidArgument`
   * **STOP immediately.**  
   * Re-check Gemini SDK docs.  
   * Only rewrite code after reading official syntax.

5. **Dependency Management:**
   * Use `uv` or `pip`—but DO NOT reinstall existing packages.
   * Keep dependencies minimal:
     - streamlit  
     - google-generativeai  
     - PyPDF2  
     - pytesseract  
     - Pillow  
     - markdown-it-py  

## 3. Architecture & File Structure

```text
.
├── .env                     # Environment variables (GEMINI_API_KEY)
├── summarizer_bot.py        # All AI logic: summarize, extract, generate quizzes
├── extractor.py             # PDF / Text extraction
├── app.py                   # Streamlit UI
├── prompts.py               # Prompt templates (strict, minimal)
└── pyproject.toml           # Project dependencies (uv / pip)
