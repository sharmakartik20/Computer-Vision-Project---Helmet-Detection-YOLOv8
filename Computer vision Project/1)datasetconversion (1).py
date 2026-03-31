import os
import xml.etree.ElementTree as ET
from PIL import Image

# Define class mapping (example: "With Helmet" -> class ID 0)
class_mapping = {"With Helmet": 0}

# Function to convert XML to YOLO format
def convert_xml_to_yolo(xml_file, image_width, image_height, label_folder):
    tree = ET.parse(xml_file)
    root = tree.getroot()

    base_name = os.path.basename(xml_file).replace('.xml', '.txt')
    label_file = os.path.join(label_folder, base_name)
    
    with open(label_file, 'w') as f:
        for obj in root.findall('object'):
            class_name = obj.find('name').text
            if class_name not in class_mapping:
                continue
            
            class_id = class_mapping[class_name]
            bndbox = obj.find('bndbox')
            
            xmin = int(bndbox.find('xmin').text)
            ymin = int(bndbox.find('ymin').text)
            xmax = int(bndbox.find('xmax').text)
            ymax = int(bndbox.find('ymax').text)
            
            center_x = (xmin + xmax) / 2.0 / image_width
            center_y = (ymin + ymax) / 2.0 / image_height
            width = (xmax - xmin) / float(image_width)
            height = (ymax - ymin) / float(image_height)
            
            f.write(f"{class_id} {center_x} {center_y} {width} {height}\n")

# Paths
base_path = r"C:\Users\asus\Downloads"  # Replace with your Downloads path if different
xml_folder = os.path.join(base_path, "annotations")
image_folder = os.path.join(base_path, "images")
label_folder = os.path.join(base_path, "labels")

# Ensure the labels folder exists
os.makedirs(label_folder, exist_ok=True)

# Process all XML files
for xml_file in os.listdir(xml_folder):
    if xml_file.endswith('.xml'):
        xml_path = os.path.join(xml_folder, xml_file)
        
        image_name = xml_file.replace('.xml', '.png')  # or '.jpg' depending on your images
        image_path = os.path.join(image_folder, image_name)
        
        if not os.path.exists(image_path):
            print(f"Warning: Image file {image_name} not found. Skipping.")
            continue
        
        with Image.open(image_path) as img:
            image_width, image_height = img.size
        
        convert_xml_to_yolo(xml_path, image_width, image_height, label_folder)

print("All XML files have been converted to YOLO format!")
