import cv2
from ultralytics import YOLO

# Load the trained YOLO model
model = YOLO(r"C:\Users\asus\.vscode\runs\detect\train\weights\best.pt")  # Update the path to your best.pt file

def run_inference(video_path):
    # Check if the input is a URL or local file
    if video_path.startswith('http'):
        # If it's a URL, open it directly
        cap = cv2.VideoCapture(video_path)
    else:
        # Otherwise, treat it as a local file
        cap = cv2.VideoCapture(video_path)

    # Check if the video was opened successfully
    if not cap.isOpened():
        print("Error: Could not open video.")
        return

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        
        # Perform inference on the current frame
        results = model(frame)

        # Draw bounding boxes on the frame (if any detections)
        frame_with_boxes = results[0].plot()

        # Show the video with bounding boxes
        cv2.imshow('Helmet Detection - Video', frame_with_boxes)

        # Press 'q' to quit the video window
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release video capture object and close display window
    cap.release()
    cv2.destroyAllWindows()

# Provide either a local video file path or a URL
video_path = r'phttps://www.youtube.com/watch?v=0hnzrgOw-xM'  # Replace with the path to your video or a video URL

run_inference(video_path)
