import os
from pdf2image import convert_from_bytes

UPLOAD_DIR = "uploads"

def process_pdf(file):

    pdf_bytes = file.file.read()

    pages = convert_from_bytes(pdf_bytes)

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    image_paths = []

    for i, page in enumerate(pages):

        path = f"{UPLOAD_DIR}/page_{i}.png"

        page.save(path)

        image_paths.append(path)

    return {
        "total_pages": len(image_paths),
        "images": image_paths
    }