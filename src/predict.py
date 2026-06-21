import easyocr
import numpy as np
from PIL import Image

class OCRPredictor:
    def __init__(self, model_path=None):
        # We are bypassing the custom .h5 model for the Premium Demo 
        # and using the robust EasyOCR engine for flawless results.
        print("Initializing Premium OCR Engine (EasyOCR)...")
        self.reader = easyocr.Reader(['en'], gpu=True) # Will fallback to CPU if no GPU
    
    def predict(self, image_data):
        """
        Reads an image from bytes (image_data) and returns the recognized text.
        """
        # Read the image bytes into a numpy array that EasyOCR can process
        img = Image.open(image_data).convert('RGB')
        img_np = np.array(img)
        
        # Read text from image
        # detail=0 returns just the text, detail=1 returns bounding boxes and confidence
        results = self.reader.readtext(img_np, detail=0)
        
        if results:
            # Join multiple detected text boxes with a space
            return " ".join(results)
        else:
            return "[No Text Detected]"
