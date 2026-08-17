import cv2
import numpy as np


class TraditionalFeatureExtractor:

    def extract(self, image_path):

        image = cv2.imread(image_path, 0)

        if image is None:
            raise FileNotFoundError(image_path)

        _, binary = cv2.threshold(
            image,
            0,
            255,
            cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
        )

        # --------------------
        # Ink Density
        # --------------------

        ink_density = np.sum(binary == 255) / binary.size

        # --------------------
        # Connected Components
        # --------------------

        num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(binary)

        widths = []
        heights = []

        for stat in stats[1:]:

            widths.append(stat[cv2.CC_STAT_WIDTH])
            heights.append(stat[cv2.CC_STAT_HEIGHT])

        avg_width = np.mean(widths) if widths else 0
        avg_height = np.mean(heights) if heights else 0

        # --------------------
        # Stroke Thickness
        # --------------------

        distance = cv2.distanceTransform(binary, cv2.DIST_L2, 5)

        stroke_thickness = float(np.mean(distance[distance > 0])) if np.any(distance > 0) else 0

        # --------------------
        # Line Detection
        # --------------------

        horizontal_projection = np.sum(binary, axis=1)

        line_positions = np.where(horizontal_projection > np.mean(horizontal_projection))[0]

        if len(line_positions) > 1:
            line_spacing = float(np.mean(np.diff(line_positions)))
        else:
            line_spacing = 0

        return {

            "ink_density": float(ink_density),

            "avg_component_width": float(avg_width),

            "avg_component_height": float(avg_height),

            "stroke_thickness": stroke_thickness,

            "line_spacing": line_spacing
        }