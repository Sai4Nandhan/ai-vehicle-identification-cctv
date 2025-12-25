import cv2
import numpy as np

def get_vehicle_color(cropped_img):
    if cropped_img is None or cropped_img.size == 0:
        return "Grey"

    # Reduce noise
    img = cv2.GaussianBlur(cropped_img, (7, 7), 0)
    img = cv2.resize(img, (50, 50))

    # Convert to HSV
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h, s, v = np.mean(hsv, axis=(0, 1))

    # BLACK
    if v < 60:
        return "Black"

    # WHITE
    if s < 50 and v > 170:
        return "White"

    # GREY (low saturation)
    if s < 50:
        return "Grey"

    # LIMITED COLOR CLASSES (SAFE)
    if h < 15 or h > 160:
        return "Red"
    elif 85 <= h < 130:
        return "Blue"
    else:
        return "Grey"



