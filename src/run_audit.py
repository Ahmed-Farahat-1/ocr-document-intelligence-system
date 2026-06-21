import os
import time
import requests
from io import BytesIO
import json
import subprocess

report = {}

# 1. Inspect the .h5 model
print("Inspecting .h5 model...")
try:
    import tensorflow as tf
    model_path = r'g:\Projects Ai\Portfolio_Production\OCR_Rebuild\models\best_model.h5'
    model = tf.keras.models.load_model(model_path)
    report['h5_model'] = {
        'status': 'Loaded',
        'framework': 'TensorFlow/Keras',
        'input_shape': str(model.input_shape),
        'output_shape': str(model.output_shape),
        'num_layers': len(model.layers),
        'params': model.count_params()
    }
except Exception as e:
    report['h5_model'] = {'status': 'Error', 'error': str(e)}

# 2. Check predict.py for active model
print("Checking active model in predict.py...")
with open(r'g:\Projects Ai\Portfolio_Production\OCR_Rebuild\src\predict.py', 'r') as f:
    predict_code = f.read()
if 'easyocr' in predict_code:
    report['active_model'] = 'EasyOCR (Third-Party Library)'
else:
    report['active_model'] = 'Custom .h5'

# 3. End-to-End Execution Test using the FastAPI server
# We will simulate the requests directly via Python to the active model, or if the server is running, use HTTP.
# Let's just use the OCRPredictor class directly to avoid HTTP overhead and check latency.
print("Running End-to-End Execution Tests...")
from predict import OCRPredictor
from PIL import Image
import numpy as np

predictor = OCRPredictor()
test_results = []

def run_test(name, img_bytes):
    start = time.time()
    try:
        res = predictor.predict(BytesIO(img_bytes))
        latency = time.time() - start
        test_results.append({'test': name, 'status': 'Success', 'output': res, 'latency_sec': round(latency, 2)})
    except Exception as e:
        latency = time.time() - start
        test_results.append({'test': name, 'status': 'Error', 'error': str(e), 'latency_sec': round(latency, 2)})

# 1. Valid OCR image (create a small dummy valid image)
img_valid = Image.new('RGB', (300, 50), color = (255, 255, 255))
b_valid = BytesIO()
img_valid.save(b_valid, format='PNG')
run_test('Valid Image', b_valid.getvalue())

# 2. Large image
img_large = Image.new('RGB', (4000, 4000), color = (0, 0, 0))
b_large = BytesIO()
img_large.save(b_large, format='PNG')
run_test('Large Image', b_large.getvalue())

# 3. Low quality image (small, compressed)
img_lq = Image.new('RGB', (20, 10), color = (100, 100, 100))
b_lq = BytesIO()
img_lq.save(b_lq, format='JPEG', quality=1)
run_test('Low Quality Image', b_lq.getvalue())

# 4. Empty image
run_test('Empty Image', b'')

# 5. Wrong extension (a text file acting as an image)
run_test('Wrong Extension (txt file)', b'This is a text file, not an image')

report['execution_tests'] = test_results

with open('audit_results.json', 'w') as f:
    json.dump(report, f, indent=4)
print("Audit complete.")
