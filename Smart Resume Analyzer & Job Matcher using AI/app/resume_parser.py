import fitz  # PyMuPDF

def extract_text_from_pdf(file_path):
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text.strip()

# Project by Bangla Tarun
# Email: mudhirajtarun04@gmail.com
# Mobile: 8328057396