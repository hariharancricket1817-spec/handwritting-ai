import cv2
import os


def preprocess_image(image_path, output_folder):

    os.makedirs(output_folder, exist_ok=True)

    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(f"Cannot read image: {image_path}")

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Remove small noise
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    # Convert to black and white
    binary = cv2.adaptiveThreshold(
        blur,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11,
        2,
    )

    filename = os.path.basename(image_path)
    output_path = os.path.join(output_folder, filename)

    cv2.imwrite(output_path, binary)

    return output_path


def preprocess_folder(input_folder, output_folder):
    """
    Preprocess all PNG/JPG images inside a folder.
    Returns a list of processed image paths.
    """

    os.makedirs(output_folder, exist_ok=True)

    processed_files = []

    for file in sorted(os.listdir(input_folder)):

        if file.lower().endswith((".png", ".jpg", ".jpeg")):

            image_path = os.path.join(input_folder, file)

            output_path = preprocess_image(
                image_path,
                output_folder
            )

            processed_files.append(output_path)

    return processed_files