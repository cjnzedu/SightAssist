# SightAssist

SightAssist is a computer vision accessibility project designed to help individuals who are blind or visually impaired better understand their surroundings through AI-powered visual assistance.

## Motivation

Inspired by my experiences growing up with a visually impaired father, I wanted to explore how artificial intelligence and computer vision could improve accessibility and support greater independence.

Through this project, I aim to develop a practical accessibility tool while strengthening my understanding of computer vision, machine learning, and software engineering.

## Current Features — v0.1

- Image loading and input validation
- Image dimension, channel, and data type extraction
- Image resizing and color space conversion
- Pixel normalization for future machine learning integration
- Brightness and pixel intensity analysis
- Image visualization using OpenCV
- Cross-platform file path handling

## Technologies

- **Python** — Core programming language
- **OpenCV** — Computer vision and image processing
- **NumPy** — Numerical operations and statistical analysis
- **Matplotlib** — Data and image visualization
- **Git & GitHub** — Version control

## Project Structure

```text
SightAssist/
├── data/
│   └── images/
├── experiments/
│   └── opencv_basics.py
├── notebooks/
├── src/
│   ├── image_processing.py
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

### 4. Run the application

```bash
python src/main.py
```

The program processes sample images, displays image information and brightness statistics, and opens each image