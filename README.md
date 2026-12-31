# SightAssist

SightAssist is a computer vision accessibility project designed to help individuals who are blind or visually impaired better understand their surroundings through AI-powered visual assistance.

## Motivation

Inspired by my experiences growing up around those who were visually impaired, I wanted to explore how artificial intelligence and computer vision could improve accessibility and support greater independence.

Through this project, I aim to develop a practical accessibility tool while strengthening my understanding of computer vision, machine learning, and software engineering.

## Current Features — v0.1

- Image loading and input validation
- Image dimension, channel, and data type extraction
- Image resizing and color space conversion
- Pixel normalization for future machine learning integration
- Brightness and pixel intensity analysis
- Image visualization using OpenCV
- Cross-platform file path handling

### v0.2 — Real-Time Camera Processing

- Real-time webcam capture and frame processing
- Non-blocking brightness analysis at one-second intervals
- Experimental threshold-based low-light detection
- Dynamic, color-coded lighting status overlay
- Modular camera processing and resource management

### v0.3 — PyTorch Integration

- Integrated PyTorch into the existing computer vision pipeline.
- Implemented NumPy-to-tensor conversion for preprocessed images.
- Converted image dimensions from channels-last (HWC) to
  channels-first (CHW) format.
- Added batch dimension support for neural network inputs.
- Verified tensor shape, data type, and normalized pixel values.
- Established the foundation for future deep learning model integration.

## Technologies

- **Python** — Core programming language
- **OpenCV** — Computer vision and image processing
- **NumPy** — Numerical operations and statistical analysis
- **Matplotlib** — Data and image visualization
- **Git & GitHub** — Version control
- **PyTorch** — Tensor processing and deep learning
- **Torchvision** — Computer vision datasets, transformations,
  and future model integration

## Project Structure

```text
SightAssist/
├── data/
│   └── images/
├── experiments/
│   └── opencv_basics.py
├── notebooks/
├── src/
│   ├── camera.py
│   ├── image_processing.py
│   ├── tensor_processing.py
│   └── main.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/cjnzedu/SightAssist
cd SightAssist
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```
Install the CPU version of PyTorch and torchvision:

```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

Install the remaining project dependencies:

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python src/main.py
```

To launch the live webcam with low-light detection:

```bash
python src/camera.py
```
Press `q` to exit the webcam window.

To test the PyTorch image-to-tensor pipeline:

```bash
python src/tensor_processing.py
```
