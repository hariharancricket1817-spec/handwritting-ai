from ai.pdf_converter import convert_pdf_to_images

pdf_path = "uploads/reference/23ucs014/resume.pdf"

output_folder = "temp/23ucs014"

images = convert_pdf_to_images(pdf_path, output_folder)

print("\nPDF Converted Successfully\n")

for img in images:
    print(img)