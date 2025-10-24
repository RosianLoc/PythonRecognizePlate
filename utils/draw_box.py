import cv2
import pytesseract

def draw_boxes(image):
    h, w, _ = image.shape
    boxes = pytesseract.image_to_boxes(image)

    for b in boxes.splitlines():
        b = b.split(' ')
        x, y, x2, y2 = int(b[1]), int(b[2]), int(b[3]), int(b[4])
        cv2.rectangle(image, (x, h - y2), (x2, h - y), (0, 255, 0), 2)

        return image