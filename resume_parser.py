import boto3
from pdfminer.high_level import extract_text
from docx import Document

def parse_pdf(file_path):
    text = extract_text(file_path)
    return text

def parse_docx(file_path):
    doc = Document(file_path)
    text = "\n".join([para.text for para in doc.paragraphs])
    return text

# Example usage
if __name__ == "__main__":
    file_path = "example_resume.pdf"  # or example_resume.docx
    if file_path.endswith(".pdf"):
        print(parse_pdf(file_path))
    elif file_path.endswith(".docx"):
        print(parse_docx(file_path))
