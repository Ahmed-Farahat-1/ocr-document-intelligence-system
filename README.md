# Enterprise OCR: Handwritten Name Recognition

## Quick Start
1. Clone the repository: `git clone <url>`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the FastAPI Server: `uvicorn src.main:app --reload`
4. Open your browser and navigate to `http://localhost:8000` to test the Web UI.

## Business Value
Extracting handwritten names from paper forms, checks, and legal documents manually is a massive operational bottleneck. This project provides a deployable REST API that instantly converts cropped handwritten images into structured text, radically reducing data-entry errors and administrative costs for FinTech, Healthcare, and Legal Tech organizations.

## Demo Preview
*(Insert GIF here showing the drag-and-drop Web UI returning an OCR prediction in real-time)*

## Architecture
This project utilizes a **CRNN (Convolutional Recurrent Neural Network)**:
- **CNN Backbone**: VGG16 (pre-trained) is used to extract robust spatial features from the raw image pixels.
- **RNN Sequence Layer**: Two layers of Bidirectional LSTMs process the image features sequentially, capturing the context of adjacent characters.
- **CTC Loss**: Connectionist Temporal Classification loss allows the network to train without needing character-level bounding box annotations, predicting the entire sequence directly.

## Dataset
- **Format**: Over 400,000 cropped RGB images (300x50 pixels) of handwritten names, along with CSV labels.
- **Size**: ~2.6 GB.

## Results
*(Training is currently contained within the notebook. Results to be populated upon execution of the full 400k dataset).*

## Metrics
- **CTC Loss**: Used during training to handle alignment.
- **Character Error Rate (CER)** & **Word Error Rate (WER)**: Standard OCR metrics to be implemented for final validation.

## Inference Pipeline
1. `preprocess()`: Loads the image, resizes to 300x50, normalizes by 255.0, and transposes the dimensions.
2. `predict()`: Feeds the tensor through the CRNN.
3. `decode()`: Uses Keras CTC decoding (`ctc_decode`) to collapse repeated characters and remove blanks, returning the final string.

## Future Improvements
- Refactor the Jupyter notebook into `train.py` and `predict.py` scripts.
- Train on the entire 400k dataset.
- Containerize the FastAPI microservice via Docker for cloud deployment.
