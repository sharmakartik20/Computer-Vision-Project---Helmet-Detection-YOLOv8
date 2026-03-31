import os
from ultralytics import YOLO

# Print current working directory to ensure correct location
print("Current working directory:", os.getcwd())

# Specify the correct path to data.yaml
data_path = "C:/Users/asus/.vscode/python/hemet_detection/data.yaml"
  # Adjust this to the correct relative or absolute path

# Load the trained model
model = YOLO("runs/detect/train/weights/best.pt")

# Perform validation
results = model.val(data=data_path)

# Display the results
print(results)
