import cv2

from ai.handwriting_region import HandwritingRegionDetector

detector = HandwritingRegionDetector()

crop = detector.detect(
    "temp/processed/23ucs014/page_1.png"
)

cv2.imwrite(
    "temp/23ucs014/cropped.png",
    crop
)

print("Handwriting Region Saved")