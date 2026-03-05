import cv2
import pytesseract
from PIL import Image
from langdetect import detect, DetectorFactory
import os

# Make language detection deterministic
DetectorFactory.seed = 0

# Hardcode Tesseract path (recommended)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text_and_language(image_path):
    if not os.path.exists(image_path):
        return {"status": "error", "message": "Image not found"}

    image = cv2.imread(image_path)
    if image is None:
        return {"status": "error", "message": "Invalid image"}

    # Preprocessing (improves accuracy)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (3, 3), 0)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

    pil_image = Image.fromarray(thresh)

    custom_config = r'--oem 3 --psm 6'
    text = pytesseract.image_to_string(pil_image, config=custom_config)

    cleaned_text = text.strip()

    if not cleaned_text:
        return {"status": "error", "message": "No text detected"}

    try:
        language = detect(cleaned_text)
    except:
        language = "unknown"

    return {
        "status": "success",
        "text": cleaned_text,
        "language": language,
        "characters": len(cleaned_text)
    }


if __name__ == "__main__":
    result = extract_text_and_language("telugu.jpg")
    print(result)