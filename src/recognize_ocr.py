from vietocr.tool.predictor import Predictor
from vietocr.tool.config import Cfg
from PIL import Image
import cv2

class OCRReader:
    def __init__(self):
        config = Cfg.load_config_from_name('vgg_seq2seq')
        config['cnn']['pretrained'] = True
        config['device'] = 'cpu'
        self.detector = Predictor(config)

    def read_plate(self, plate_image):
        img_pil = Image.fromarray(cv2.cvtColor(plate_image, cv2.COLOR_BGR2RGB))
        text = self.detector.predict(img_pil)
        return text



        