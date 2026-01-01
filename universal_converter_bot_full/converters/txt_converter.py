from fpdf import FPDF
import os

def txt_to_pdf(txt_path, output_path):
    if not os.path.exists(txt_path):
        raise FileNotFoundError(f"{txt_path} not found.")
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", size=12)
    with open(txt_path, "r", encoding="utf-8") as file:
        for line in file:
            pdf.multi_cell(0, 10, line.strip())
    pdf.output(output_path)
