import os
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

# Set your base data folder
BASE_PATH = "/Users/kirandeepkaur/repos/winter_road_condition/data"

# Classes and labels
CLASSES = {
    "clear": 0,
    "snowy": 1,
    "icy": 2
}

IMAGE_SIZE = (224, 224)

def load_images():
    X = []
    y = []

    for class_name, label in CLASSES.items():
        folder_path = os.path.join(BASE_PATH, class_name)
        files = os.listdir(folder_path)

        print(f"Loading {class_name} images...")
        
        for file in files:
            file_path = os.path.join(folder_path, file)

            # Skip non-image files
            if not (file.endswith(".jpg") or file.endswith(".png") or file.endswith(".jpeg")):
                continue

            # Load image
            img = Image.open(file_path).convert("RGB")
            img = img.resize(IMAGE_SIZE)
            img_array = np.array(img) / 255.0   # normalize

            X.append(img_array)
            y.append(label)

    print("Loading complete!")
    return np.array(X), np.array(y)

if __name__ == "__main__":
    X, y = load_images()
    print("X shape:", X.shape)
    print("y shape:", y.shape)

    # Show first image
    plt.imshow(X[0])
    plt.title(f"Label: {y[0]}")
    plt.axis('off')
    plt.show()
