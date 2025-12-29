import fitz  # PyMuPDF
from pptx import Presentation
import os

def extract_text(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext == ".pdf":
        return _extract_from_pdf(file_path)
    elif ext == ".pptx":
        return _extract_from_pptx(file_path)
    else:
        raise ValueError(f"Unsupported file format: {ext}")

def _extract_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def _extract_from_pptx(pptx_path):
    prs = Presentation(pptx_path)
    text = ""
    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text += shape.text + "\n"
    return text