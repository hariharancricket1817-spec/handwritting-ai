import cv2
import numpy as np


class PageQuality:

    def calculate_weight(self, image_path):

        image = cv2.imread(image_path, 0)

        _, binary = cv2.threshold(
            image,
            0,
            255,
            cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
        )

        ink_pixels = np.sum(binary == 255)

        total_pixels = binary.size

        density = ink_pixels / total_pixels

        return density