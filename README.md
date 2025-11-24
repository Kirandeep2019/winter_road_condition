# Winter Road Condition Classifier

A hybrid **image + weather** machine learning project to classify road conditions into categories like *clear*, *snowy*, and *icy*.

## 🚀 Project Overview

This project builds a convolutional neural network (CNN) that can predict the condition of a road from images.  
You can train the model using organized datasets, and later serve it via an API to make predictions on new images.

**Why this project?**  
- Helps with automatic road safety monitoring  
- Combines weather data and image data (future version)  
- Good portfolio project: ML + computer vision + API

## 📁 Folder Structure

winter_road_condition/
├── data/
│ ├── clear/ # Images of clear roads
│ ├── snowy/ # Images with snow
│ └── icy/ # Images with ice
│
├── scripts/ # Python scripts
│ ├── load_data.py # Load and preprocess images
│ ├── train_model.py # Train CNN (you will write this)
│ └── test_images.py # Quick script to test image loading
│
├── models/ # Saved models
│ └── road_condition_model.h5
│
└── README.md # This file

## 🛠️ Setup & Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/Kirandeep2019/winter_road_condition.git
   cd winter_road_condition

**2. Create a virtual environment**

python3 -m venv venv
source venv/bin/activate    # macOS / Linux


**3. Install dependencies**

pip install -r requirements.txt
# If you don’t have requirements.txt, you can run:
# pip install tensorflow fastapi uvicorn pillow pandas scikit-learn matplotlib


4. **(macOS only) Accept Xcode license**

sudo xcodebuild -license
# Scroll and type "agree"

Load & Preprocess Data
python scripts/load_data.py


This script will load images from the data/ folders, resize them, normalize them, and output X (images) and y (labels).

Train the Model
python scripts/train_model.py


This will train a simple CNN to classify images into “clear”, “snowy”, or “icy”, and save the trained model in the models/ folder.
