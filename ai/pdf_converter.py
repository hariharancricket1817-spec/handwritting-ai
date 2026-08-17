import os
import fitz  # PyMuPDF


def convert_pdf_to_images(pdf_path, output_folder):

    os.makedirs(output_folder, exist_ok=True)

    document = fitz.open(pdf_path)

    image_paths = []

    for page_number in range(len(document)):

        page = document.load_page(page_number)

        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))

        image_name = f"page_{page_number + 1}.png"

        image_path = os.path.join(output_folder, image_name)

        pix.save(image_path)

        image_paths.append(image_path)

    document.close()

    return image_paths