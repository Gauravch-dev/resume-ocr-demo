import pytesseract
from pdf2image import convert_from_path

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def read_scanned_pdf(path):
    """
    Extract text from scanned PDF using OCR
    """
    text = ""
    images = convert_from_path(path)

    for img in images:
        text += pytesseract.image_to_string(img) + " "

    return text
