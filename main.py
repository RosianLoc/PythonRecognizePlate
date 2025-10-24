import cv2
from utils.draw_box import draw_boxes
from utils.progess import progess_image
from ocr_reader import read_plate

if __name__ == '__main__':
    image_path = "data/plates.jpg"
    original, progessed = progess_image(image_path)
    cv2.imwrite("data/plates.jpg", progessed)

    text = read_plate(progessed)
    print("Plates: ", text)
    
    boxed = draw_boxes(original)
    cv2.imshow("Detected Plate", boxed)
    cv2.waitKey(0)
    cv2.destroyAllWindows()