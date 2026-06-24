# Rad.AI Medical X-Ray Assistant

An AI-assisted diagnostic tool designed specifically for medical professionals and radiologists. This application leverages advanced deep learning (ResNet50 / DenseNet architectures) to analyze medical imaging (like Chest X-Rays) and detect potential findings such as Pneumonia, Effusion, and Consolidation.

The project is structured with a modern stack, separating a high-performance React (Next.js) frontend from a dedicated Python backend and training pipeline.

## Repository Structure

This repository combines both the frontend and backend components into a single workspace for easy deployment and synchronized development.

```text
rad.ai-medical-x-ray-assistant/
├── frontend/               # Next.js and React frontend (UI)
│   ├── src/app/            # Main React components & layout
│   ├── public/             # Static assets
│   ├── package.json        # Node.js dependencies
│   └── tailwind.config.ts  # Tailwind CSS configuration
│
├── backend/                # Python Dash API / Backend
│   ├── app.py              # Main entrypoint for the backend
│   ├── callbacks.py        # Dash application callbacks
│   ├── prediction_2.py     # Inference logic (Grad-CAM & Model predictions)
│   ├── chest_xray_model.h5 # The lightweight model used directly by the backend
│   └── components/         # Modular Python components for the backend UI
│
├── models/                 # Model Checkpoints
│   └── best_model.h5       # The heavier, optimized trained model (98MB)
│
├── training_scripts/       # Deep Learning & Data Prep Scripts
│   ├── dataset prepration.py  
│   ├── resnet50 training.py
│   ├── densnet.py
│   ├── model perfomace.py
│   └── data analytics.py
│
└── .gitignore              # Combined rules for Python & Node.js
```

## Tech Stack

- Frontend: Next.js 16, React 19, TailwindCSS
- Backend: Python, Dash, Plotly
- Machine Learning: TensorFlow, Keras, OpenCV
- Techniques: ResNet50/DenseNet for feature extraction, Grad-CAM for heatmap visualization.

---

## Setup & Installation

To avoid breaking the application, the frontend and backend must be run independently.

### 1. Backend Setup (Python)
The backend manages image uploads, runs inferences against the trained deep learning model, and generates Grad-CAM heatmaps.

```bash
# Navigate to the backend directory
cd backend

# Create a virtual environment (recommended)
python -m venv .venv
# Activate on Windows:
.venv\Scripts\activate
# Activate on Mac/Linux:
source .venv/bin/activate

# Install required dependencies
# (Ensure you install tensorflow, dash, opencv-python, numpy)
pip install -r requirements.txt

# Start the server
python app.py
```
*The Python application typically runs on `http://localhost:8050`.*

### 2. Frontend Setup (React/Next.js)
The frontend serves as the main interactive dashboard for the radiologists.

```bash
# Navigate to the frontend directory
cd frontend

# Install Node dependencies
npm install

# Start the development server
npm run dev
```
*The Next.js application will run on `http://localhost:3000`.*

---

## Machine Learning & Training Scripts
If you wish to re-train the models or adjust hyperparameters, navigate to the `training_scripts/` directory.

- `dataset prepration.py`: Handles image resizing, normalization, and splitting into train/val/test datasets.
- `resnet50 training.py` / `densnet.py`: Script to construct the neural network architecture and execute training loops.
- `model perfomace.py`: Evaluate model checkpoints and generate confusion matrices/accuracy reports.

## Git & Shipping Note
A comprehensive `.gitignore` has been added to the root directory to automatically exclude large caches (`node_modules/`, `__pycache__/`, `.next/`). However, the trained `.h5` files are explicitly tracked so that the repository contains a working state of the AI model. 
*Note: GitHub limits files > 100MB, but the models included here are well within that threshold.*

## Contributing
For frontend edits, interact with `frontend/src/app/`.
For model inference changes or heatmap calculations, update `backend/prediction_2.py`.
