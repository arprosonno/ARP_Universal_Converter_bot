from pdf2image import convert_from_path
import os

def pdf_to_images(pdf_path, output_dir, image_format="png"):
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"{pdf_path} not found.")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    images = convert_from_path(pdf_path)
    output_files = []
    for i, img in enumerate(images, start=1):
        output_path = os.path.join(output_dir, f'page_{i}.{image_format}')
        img.save(output_path, image_format.upper())
        output_files.append(output_path)
    return output_files
