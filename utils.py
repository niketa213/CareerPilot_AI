from PyPDF2 import PdfReader
import re

def extract_pdf_text(uploaded_file):
    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text() or ""
        text += page_text + "\n"
    return text.strip()

def clean_text(text):
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text