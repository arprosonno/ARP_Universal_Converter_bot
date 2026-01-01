from PIL import Image
import img2pdf
import os

def images_to_pdf(image_paths, output_path):
    if not image_paths:
        raise ValueError("No images provided.")
    for img in image_paths:
        if not os.path.exists(img):
            raise FileNotFoundError(f"{img} not found.")
    with open(output_path, "wb") as f:
        f.write(img2pdf.convert(image_paths))
