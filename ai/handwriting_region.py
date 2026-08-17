import cv2
import os


class HandwritingRegionDetector:

    def detect(self, image_path):

        image = cv2.imread(image_path)

        if image is None:
            raise FileNotFoundError(image_path)

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        _, binary = cv2.threshold(
            gray,
            0,
            255,
            cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
        )

        kernel = cv2.getStructuringElement(
            cv2.MORPH_RECT,
            (25, 5)
        )

        connected = cv2.morphologyEx(
            binary,
            cv2.MORPH_CLOSE,
            kernel
        )

        contours, _ = cv2.findContours(
            connected,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        if len(contours) == 0:
            return image

        x_min = image.shape[1]
        y_min = image.shape[0]
        x_max = 0
        y_max = 0

        for contour in contours:

            x, y, w, h = cv2.boundingRect(contour)

            x_min = min(x_min, x)
            y_min = min(y_min, y)

            x_max = max(x_max, x + w)
            y_max = max(y_max, y + h)

        cropped = image[y_min:y_max, x_min:x_max]

        return cropped

    def process_folder(self, input_folder, output_folder):

        os.makedirs(output_folder, exist_ok=True)

        processed = []

        for file in sorted(os.listdir(input_folder)):

            if file.lower().endswith((".png", ".jpg", ".jpeg")):

                image_path = os.path.join(input_folder, file)

                cropped = self.detect(image_path)

                output_path = os.path.join(output_folder, file)

                cv2.imwrite(output_path, cropped)

                processed.append(output_path)

        return processed