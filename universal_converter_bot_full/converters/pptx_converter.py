from pptx import Presentation
from fpdf import FPDF
import os

def pptx_to_pdf(pptx_path, output_path):
    if not os.path.exists(pptx_path):
        raise FileNotFoundError(f"{pptx_path} not found.")
    prs = Presentation(pptx_path)
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", size=12)
    for slide in prs.slides:
        pdf.add_page()
        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text.strip():
                pdf.multi_cell(0, 10, shape.text.strip())
    pdf.output(output_path)
