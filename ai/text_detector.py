import cv2
import numpy as np


class TextDetector:

    def detect(self, image_path):

        image = cv2.imread(image_path, 0)

        if image is None:
            raise FileNotFoundError(image_path)

        _, binary = cv2.threshold(
            image,
            0,
            255,
            cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
        )

        num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(binary)

        printed = 0
        handwritten = 0

        for stat in stats[1:]:

            w = stat[cv2.CC_STAT_WIDTH]
            h = stat[cv2.CC_STAT_HEIGHT]
            area = stat[cv2.CC_STAT_AREA]

            if area < 15:
                continue

            aspect = w / max(h, 1)

            # Printed characters are usually uniform
            if 0.4 < aspect < 1.4 and h > 12:
                printed += 1
            else:
                handwritten += 1

        total = printed + handwritten

        if total == 0:
            return {
                "printed_ratio": 0,
                "handwritten_ratio": 0,
                "document_type": "UNKNOWN"
            }

        printed_ratio = printed / total
        handwritten_ratio = handwritten / total

        if printed_ratio > 0.85:
            doc_type = "PRINTED"

        elif handwritten_ratio > 0.60:
            doc_type = "HANDWRITTEN"

        else:
            doc_type = "MIXED"

        return {
            "printed_ratio": printed_ratio,
            "handwritten_ratio": handwritten_ratio,
            "document_type": doc_type
        }