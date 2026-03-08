# Image Classification Web App

A Flask-based web application for image classification using a pre-trained deep learning model.

## Features

- Upload images for classification
- Real-time predictions
- Web-based interface
- Model performance visualization

## Project Structure

```
img class/
├── app.py                 # Flask application
├── img_class.py          # Image classification module
├── model.h5              # Pre-trained model
├── static/
│   └── style.css         # Styling
└── templates/
    ├── landing.html      # Home page
    └── prediction.html   # Prediction page
```

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd img-class
```

2. Create a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the Flask application:
```bash
python app.py
```

Then open your browser and navigate to `http://localhost:5000`

## Model

The application uses a pre-trained deep learning model saved as `model.h5`

## License

Add your license here
