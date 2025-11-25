import PyPDF2
import pytesseract
import os

def arrange_lines(text):
    """
    Cleans and arranges extracted text line-by-line.
    Removes empty lines and extra spaces.
    """
    lines = text.split("\n")
    clean_lines = [line.strip() for line in lines if line.strip()]
    return "\n".join(clean_lines)


def extract_text_from_pdf(uploaded_file):
    """
    Extracts text from a PDF file.
    uploaded_file = BytesIO (Streamlit uploader)
    """
    text = ""
    try:
        reader = PyPDF2.PdfReader(uploaded_file)

        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"

    except Exception as e:
        return f"Error extracting text from PDF: {e}"

    # 👉 Extract text arranged format mein return karein
    return arrange_lines(text)


def extract_text_from_text_file(text_file_path):
    """
    Extracts text from a plain text file.
    """
    try:
        with open(text_file_path, "r", encoding="utf-8") as file:
            text = file.read()
    except Exception as e:
        return f"Error extracting text from text file: {e}"

    # 👉 Arrange karke return karein
    return arrange_lines(text)


def extract_text(uploaded_file, file_type):
    """
    A unified function to extract text based on file type.
    """
    if file_type == "pdf":
        return extract_text_from_pdf(uploaded_file)

    elif file_type == "text":
        return extract_text_from_text_file(uploaded_file)

    else:
        return "Unsupported file type."


if __name__ == '__main__':
    # Example test for text file
    with open("dummy.txt", "w") as f:
        f.write("This is a dummy text file.\n\n\nLine 2   \n   \nLine 3")

    print("--- Text File Extraction (Arranged) ---")
    print(extract_text("dummy.txt", "text"))

    os.remove("dummy.txt")
