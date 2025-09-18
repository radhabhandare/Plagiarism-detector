import os
import pdfplumber
import docx

def extract_text_from_file(filepath):
    if filepath.endswith(".pdf"):
        with pdfplumber.open(filepath) as pdf:
            return " ".join(page.extract_text() or "" for page in pdf.pages)
    elif filepath.endswith(".docx"):
        doc = docx.Document(filepath)
        return " ".join(p.text for p in doc.paragraphs)
    elif filepath.endswith(".txt"):
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    return ""
