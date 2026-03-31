from ultralytics import YOLO

# Load YOLO model pre-trained on COCO (You can change this to a smaller or larger model if needed)
model = YOLO("yolov8n.pt")  # This is the base YOLOv8 model

# Train the model
model.train(
    data="C:/Users/asus/.vscode/python/hemet_detection/data.yaml",  # Path to your dataset config file
    epochs=50,  # Number of epochs (you can increase this depending on the dataset size)
    imgsz=640,  # Image size (adjust as necessary)
    batch=16,  # Batch size (you can adjust this depending on your system's memory)
    project="runs/train",  # Directory to save the training results
    name="helmet_detection",  # Folder name inside the project directory
    exist_ok=True  # If True, will overwrite any existing results
)

# Optionally, you can save the best weights manually, though YOLO does this by default
model.save("helmet_detection_model.pt")
