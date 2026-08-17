from ai.preprocess import preprocess_image

image_path = "temp/23ucs014/page_1.png"

output_folder = "temp/processed/23ucs014"

result = preprocess_image(image_path, output_folder)

print("\nPreprocessing Completed!\n")
print(result)