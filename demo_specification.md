# OCR Demo Specification

## Selected Architecture: Option B (FastAPI + Web UI)
**Reasoning**: While Streamlit and Gradio are excellent for data science portfolios, OCR in the real world is almost exclusively consumed as a REST API by other software (e.g., a banking app sending a check image to a backend). Demonstrating the ability to wrap the TensorFlow CRNN model in a high-performance **FastAPI microservice** proves true *AI Engineering* capability, not just model training. We will pair this with a simple HTML/JS frontend to allow recruiters to visually test the API.

## User Flow
1. **Landing**: The user navigates to the deployed Web UI (e.g., hosted on AWS or Render).
2. **Upload**: The user clicks a drag-and-drop zone to upload an image of a handwritten name.
3. **API Request**: The frontend converts the image to base64 or multipart-form and sends an asynchronous `POST /api/v1/predict-name` request to the FastAPI backend.
4. **Backend Processing**: 
   - FastAPI receives the image.
   - The image is passed through the `preprocess()` function (resize to 300x50, normalize).
   - The tensor is fed into the loaded Keras CRNN model.
   - The CTC output is decoded into a Python string.
5. **Response**: FastAPI returns a JSON payload: `{"prediction": "John Doe", "confidence": 0.94}`.
6. **Result Display**: The UI displays the original cropped image alongside the bold, extracted text.

## UI Screens
- **Main Screen**: A clean, minimalist interface featuring:
  - A prominent "Upload Image" dropzone.
  - 3 pre-populated "Sample Images" that the user can click to instantly test the API without needing to find their own data.
  - A results panel that dynamically populates with the JSON response and decoded text.

## Inputs
- **Frontend**: `.jpg`, `.png`, or `.jpeg` image files.
- **Backend API**: `multipart/form-data` containing the image byte stream.

## Outputs
- **Backend API**: `application/json` format.
- **Frontend**: Rendered text over the UI.

## Latency Expectations
- **Preprocessing**: < 10ms
- **Model Inference (CPU)**: 100ms - 300ms
- **CTC Decoding**: < 10ms
- **Network Overhead**: ~50ms
- **Total Expected Latency**: < 500ms (Near Real-Time)

## Hosting Recommendation
- **Backend**: Docker container hosted on **AWS App Runner**, **Render**, or **Google Cloud Run**. These platforms handle the bulky TensorFlow dependencies gracefully via Docker.
- **Frontend**: A static HTML/JS page hosted on **GitHub Pages** or **Vercel** that makes cross-origin (CORS) calls to the backend API.
