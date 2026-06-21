# GitHub Publish Checklist: OCR Project

- [ ] **Refactoring**: Extract the training loop and inference logic from `Untitled.ipynb` into `/src/train.py` and `/src/predict.py`.
- [ ] **Training**: Re-run `train.py` on a cloud GPU (or overnight locally) on the full 400k dataset to achieve high accuracy.
- [ ] **Serialization**: Ensure `model.save('best_model.h5')` executes successfully.
- [ ] **API Development**: Create `/src/main.py` utilizing FastAPI to serve the `.h5` model.
- [ ] **Frontend**: Build a simple `index.html` in a `/static` folder to allow image uploads.
- [ ] **Containerization**: Write a `Dockerfile` that installs `tensorflow`, `fastapi`, and `uvicorn`.
- [ ] **Deployment**: Push the Docker image to AWS App Runner, Google Cloud Run, or Render.
- [ ] **Documentation**: Update the `README.md` with the live API URL.
- [ ] **Media**: Record a 15-second video (for LinkedIn) showing an image being dragged into the UI and the text instantly appearing. Place this in `/video_storyboard/`.
- [ ] **Git**: Ensure the 2.6 GB `archive_3.zip` and the `/CSV` folder are explicitly listed in `.gitignore` before committing!
