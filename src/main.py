import cv2
from detect_yolo import LicensePlateDetector
from recognize_ocr import OCRReader
from save_to_db import PlateDatabase

VIDEO_PATH = "../data/video.mp4"
YOLO_MODEL_PATH = "../data/yolov8n.pt"
DB_PATH = "../database/plates.db"

detector = LicensePlateDetector(YOLO_MODEL_PATH)
ocr = OCRReader()
database = PlateDatabase(DB_PATH)

cap = cv2.VideoCapture(VIDEO_PATH)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    plates = detector.detect_plates(frame)

    for (x1, y1, x2, y2) in plates:
        plates_crop = frame[y1:y2, x1:x2]

        text = ocr.read_plate(plates_crop)

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(frame, text, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        database.insert_plate(text)
        print(f'Plate Detect: {text}')

    cv2.imshow('License Plate Recognition', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
database.close()
cv2.destroyAllWindows()