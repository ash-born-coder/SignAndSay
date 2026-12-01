# Sign & Say

A computer vision project aimed at developing a sign language recognition system using Python, OpenCV and machine learning, with a long-term focus on German Sign Language (DGS).

## Project Overview

The project explores image processing, hand landmark detection, feature extraction and gesture classification. The goal is to gradually develop a system capable of recognising hand gestures in real time.

## Current Progress

- Python development environment setup
- Image loading and visualisation using OpenCV
- Image resizing and colour space conversion
- NumPy image array exploration
- MediaPipe hand landmark detector configuration
- Successful hand detection using a pretrained model
- Extraction of hand landmark coordinates

## Technologies

- Python
- OpenCV
- MediaPipe
- NumPy
- Pandas
- Scikit-learn
- Matplotlib
- Git and GitHub

## Project Structure

```text
SignAndSay/
├── data/
│   └── images/
├── models/
├── src/
│   ├── image_test.py
│   ├── landmark_test.py
│   └── learning.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

```bash
pip install -r requirements.txt
```

## Future Development

- Landmark visualisation using OpenCV
- Video and real-time hand tracking
- Data collection and manual annotation
- Feature preprocessing
- Custom gesture classification model
- Model training and evaluation
- Sign recognition and text output

## Project Status

Under active development. The current implementation focuses on static image processing and hand landmark detection. Gesture classification and sign language recognition have not yet been implemented.