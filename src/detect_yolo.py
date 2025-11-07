from ultralytics import YOLO 
import cv2

class LicensePlateDetector:
    def __init__(self, model_path):
        self.model = YOLO(model_path)

    def detect_plates(self, frame):
        results = self.model(frame)
        plates = []
        for box in results[0].boxes.xyxy:
            x1, y1, x2, y2 = map(int, box)
            plates.append((x1, y1, x2, y2))
        return plates
    


