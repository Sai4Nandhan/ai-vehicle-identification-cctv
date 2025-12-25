from ultralytics import YOLO
import cv2

from color_utils import get_vehicle_color

# Load YOLO model once
model = YOLO("yolov8n.pt")

# Vehicle classes we care about
vehicle_classes = ["car", "motorcycle", "bus", "truck"]

def detect_vehicles(image_path):
    image = cv2.imread(image_path)
    results = model(image_path)

    best_detection = None

    for r in results:
        for box in r.boxes:
            cls_id = int(box.cls[0])
            confidence = float(box.conf[0])
            label = model.names[cls_id]

            if label in vehicle_classes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                crop = image[y1:y2, x1:x2]

                color = get_vehicle_color(crop)

                detection = {
                    "vehicle": label,
                    "color": color,
                    "confidence": round(confidence, 2),
                    "confidence_level": "High" if confidence >= 0.6 else "Low"
                }

                if best_detection is None or confidence > best_detection["confidence"]:
                    best_detection = detection

    if best_detection:
        return [best_detection]
    else:
        return []

