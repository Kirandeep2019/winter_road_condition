from PIL import Image
import matplotlib.pyplot as plt
import os

# Path to your image folder
img_path = "/Users/kirandeepkaur/repos/winter_road_condition/data/clear"

# List files inside the folder
files = os.listdir(img_path)

print("Files in folder:", files)

# Choose the first image
image_file = os.path.join(img_path, files[0])

# Load image
img = Image.open(image_file)

# Show image
plt.imshow(img)
plt.axis('off')
plt.show()
