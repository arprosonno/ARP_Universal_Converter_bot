from docx import Document
from fpdf import FPDF
import os

def docx_to_pdf(docx_path, output_path):
    if not os.path.exists(docx_path):
        raise FileNotFoundError(f"{docx_path} not found.")
    doc = Document(docx_path)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", size=12)
    for para in doc.paragraphs:
        text = para.text.strip()
        if text:
            pdf.multi_cell(0, 10, text)
    pdf.output(output_path)
