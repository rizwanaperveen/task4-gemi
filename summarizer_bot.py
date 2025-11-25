import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure the Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in environment variables. Please set it in the .env file.")

genai.configure(api_key=GEMINI_API_KEY)

# Initialize the Gemini model
# Using gemini-pro for text-only tasks as gemini-2.0-flash is not a standard model name.
# As per the instructions, if a specific model is not available, I should use a documented method.
# For text summarization and quiz generation, gemini-pro is suitable.
model = genai.GenerativeModel('gemini-2.5-flash')  # Replace with appropriate model if needed

def summarize_text(text, prompt_template):
    """
    Summarizes the given text using the Gemini model.
    """
    try:
        response = model.generate_content(f"{prompt_template}\n\nText: {text}")
        return response.text
    except Exception as e:
        return f"Error summarizing text: {e}"

def extract_concepts(text, prompt_template):
    """
    Extracts key concepts from the given text using the Gemini model.
    """
    try:
        response = model.generate_content(f"{prompt_template}\n\nText: {text}")
        return response.text
    except Exception as e:
        return f"Error extracting concepts: {e}"

def generate_quiz(text, quiz_type, prompt_template):
    """
    Generates a quiz (MCQ, Short Answer, Cloze, Flashcards) from the given text.
    """
    try:
        response = model.generate_content(f"{prompt_template}\n\nText: {text}\nQuiz Type: {quiz_type}")
        return response.text
    except Exception as e:
        return f"Error generating {quiz_type} quiz: {e}"

if __name__ == '__main__':
    # Example usage (for testing purposes)
    dummy_text = "The quick brown fox jumps over the lazy dog. This is a test sentence for summarization and quiz generation."

    # Placeholder prompt templates (will be replaced by actual prompts from prompts.py)
    summarize_prompt = "Summarize the following text:"
    concept_prompt = "Extract key concepts from the following text:"
    mcq_quiz_prompt = "Generate 3 Multiple Choice Questions from the following text:"
    
    print("--- Summarization ---")
    summary = summarize_text(dummy_text, summarize_prompt)
    print(summary)

    print("\n--- Concept Extraction ---")
    concepts = extract_concepts(dummy_text, concept_prompt)
    print(concepts)

    print("\n--- MCQ Quiz Generation ---")
    mcq_quiz = generate_quiz(dummy_text, "MCQ", mcq_quiz_prompt)
    print(mcq_quiz)
