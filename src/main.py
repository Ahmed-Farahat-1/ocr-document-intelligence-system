import os
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from predict import OCRPredictor
import io

app = FastAPI(title="OCR AI Live Demonstration")

# Paths
MODEL_PATH = r'g:\Projects Ai\Portfolio_Production\OCR_Rebuild\models\best_model.h5'
STATIC_DIR = r'g:\Projects Ai\Portfolio_Production\OCR_Rebuild\static'

# Initialize model
try:
    predictor = OCRPredictor(MODEL_PATH)
except Exception as e:
    print(f"Warning: Model could not be loaded on startup: {e}")
    predictor = None

# Ensure static dir exists
os.makedirs(STATIC_DIR, exist_ok=True)

# Mount static files
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.post("/predict")
async def predict_image(file: UploadFile = File(...)):
    if predictor is None:
        return JSONResponse(status_code=503, content={"error": "Model not loaded. Ensure best_model.h5 exists."})
    
    try:
        contents = await file.read()
        image_data = io.BytesIO(contents)
        result = predictor.predict(image_data)
        
        return {"filename": file.filename, "predicted_text": result}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@app.get("/")
async def serve_frontend():
    with open(os.path.join(STATIC_DIR, "index.html"), "r") as f:
        html_content = f.read()
    from fastapi.responses import HTMLResponse
    return HTMLResponse(content=html_content)
