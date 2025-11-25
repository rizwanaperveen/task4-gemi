# prompts.py

SUMMARIZE_PROMPT = """
Please summarize the following text concisely and accurately.
"""

CONCEPT_EXTRACTION_PROMPT = """
Identify and list the key concepts and important entities from the following text.
"""

MCQ_QUIZ_PROMPT = """
Generate {num_questions} multiple-choice questions (MCQs) from the provided text.
For each question, provide 4 options (A, B, C, D) and clearly indicate the correct answer.
Format the output as follows:

Question 1: [Question text]?
A. [Option A]
B. [Option B]
C. [Option C]
D. [Option D]
Correct Answer: [Correct Option Letter]
"""

SHORT_ANSWER_QUIZ_PROMPT = """
Generate {num_questions} short answer questions from the provided text.
For each question, provide the question and its corresponding answer.
Format the output as follows:

Question 1: [Question text]?
Answer: [Answer text]
"""