import cv2
import numpy as np


class LineQuality:

    def score(self, image_path):

        image = cv2.imread(image_path, 0)

        if image is None:
            return 0

        _, binary = cv2.threshold(
            image,
            0,
            255,
            cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
        )

        ink = np.sum(binary == 255)

        total = binary.size

        density = ink / total

        height, width = binary.shape

        aspect_ratio = width / max(height, 1)

        score = (
            density * 0.6 +
            min(aspect_ratio / 10, 1.0) * 0.4
        )

        return float(score)