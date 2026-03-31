from ultralytics import YOLO
import cv2
import requests
import numpy as np
from io import BytesIO
from PIL import Image

def run_inference(image_path):
    # Load the YOLO model with the best.pt path
    model = YOLO(r'C:\Users\DELL\Desktop\Computer vision Project\best.pt')  # Updated model path

    # Check if the image_path is a URL or a local file
    if image_path.startswith('http'):
        # Image is from a URL, fetch it
        response = requests.get(image_path)
        img = Image.open(BytesIO(response.content))
        img = np.array(img)  # Convert PIL Image to numpy array
    else:
        # Image is a local file
        img = cv2.imread(image_path)

    # Run inference
    results = model(img)

    # Show results (with bounding boxes and labels)
    result = results[0]  # Access the first result in the list
    result.show()  # This will display the image with bounding boxes

# Provide your image path or URL here
image_path = 'https://imgs.search.brave.com/f9f99mux3K1PkY4iHkSyVh-LKzOH4xFb7SeVYxjPs-0/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9tZWRp/YS5nZXR0eWltYWdl/cy5jb20vaWQvMTQ2/NDY4MTk5My9waG90/by9tYW4tcmlkaW5n/LW1vdG9yY3ljbGUt/d2l0aC1oZWxtZXQu/anBnP3M9NjEyeDYx/MiZ3PTAmaz0yMCZj/PUFrRU5naVF0czNJ/X3BSZ1BaZHNXQno1/bHhXN0tBTWFUdExV/LTBHTExpakE9'  # Update with your image path or URL

# Run inference on the image
run_inference(image_path)
