import os
import random
import shutil

# Paths
base_path = r"C:\Users\asus\Downloads"  # Replace with your base folder path
images_path = os.path.join(base_path, "images")
labels_path = os.path.join(base_path, "labels")
output_path = os.path.join(base_path, "dataset")

# Create train and val directories
train_images_path = os.path.join(output_path, "train", "images")
train_labels_path = os.path.join(output_path, "train", "labels")
val_images_path = os.path.join(output_path, "val", "images")
val_labels_path = os.path.join(output_path, "val", "labels")

os.makedirs(train_images_path, exist_ok=True)
os.makedirs(train_labels_path, exist_ok=True)
os.makedirs(val_images_path, exist_ok=True)
os.makedirs(val_labels_path, exist_ok=True)

# List all images
image_files = [f for f in os.listdir(images_path) if f.endswith(('.png', '.jpg', '.jpeg'))]

# Shuffle and split
random.shuffle(image_files)
split_index = int(0.8 * len(image_files))  # 80% for training, 20% for validation
train_files = image_files[:split_index]
val_files = image_files[split_index:]

# Copy files to train and val directories
def copy_files(file_list, src_images, src_labels, dest_images, dest_labels):
    for file in file_list:
        base_name = os.path.splitext(file)[0]
        image_src = os.path.join(src_images, file)
        label_src = os.path.join(src_labels, f"{base_name}.txt")

        if os.path.exists(label_src):  # Only copy if the label file exists
            shutil.copy(image_src, dest_images)
            shutil.copy(label_src, dest_labels)

copy_files(train_files, images_path, labels_path, train_images_path, train_labels_path)
copy_files(val_files, images_path, labels_path, val_images_path, val_labels_path)

print("Dataset split completed!")
