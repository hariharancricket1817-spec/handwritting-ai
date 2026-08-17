import os
import cv2
import numpy as np


class LineSegmenter:

    def segment(self, image_path, output_folder):

        os.makedirs(output_folder, exist_ok=True)

        image = cv2.imread(image_path, 0)

        if image is None:
            raise FileNotFoundError(image_path)

        _, binary = cv2.threshold(
            image,
            0,
            255,
            cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
        )

        projection = np.sum(binary, axis=1)

        threshold = projection.max() * 0.15

        lines = []
        start = None

        for i, value in enumerate(projection):

            if value > threshold and start is None:
                start = i

            elif value <= threshold and start is not None:

                end = i

                if end - start > 10:
                    lines.append((start, end))

                start = None

        # If last line reaches end of page
        if start is not None:
            lines.append((start, len(projection)))

        saved = []

        for idx, (y1, y2) in enumerate(lines):

            crop = image[y1:y2, :]

            filename = os.path.join(
                output_folder,
                f"line_{idx+1}.png"
            )

            cv2.imwrite(filename, crop)

            saved.append(filename)

        return saved

    def process_folder(self, input_folder, output_folder):

        os.makedirs(output_folder, exist_ok=True)

        all_lines = []

        for file in sorted(os.listdir(input_folder)):

            if file.lower().endswith((".png", ".jpg", ".jpeg")):

                image_path = os.path.join(input_folder, file)

                page_name = os.path.splitext(file)[0]

                page_output = os.path.join(output_folder, page_name)

                lines = self.segment(
                    image_path,
                    page_output
                )

                all_lines.extend(lines)

        return all_lines