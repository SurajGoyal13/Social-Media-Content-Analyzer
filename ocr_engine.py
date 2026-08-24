import os

import pytesseract
from PIL import Image


TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

if os.path.exists(TESSERACT_PATH):
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH


def extract_text_from_image(image_path):
    image = Image.open(image_path)

    text = pytesseract.image_to_string(
        image,
        config="--psm 6"
    )

    return text.strip()