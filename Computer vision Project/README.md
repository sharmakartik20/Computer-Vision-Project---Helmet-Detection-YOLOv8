
# 🪖 Helmet Detection using YOLOv8

## 🚀 Overview
This project provides an end-to-end **helmet detection pipeline** built using **Ultralytics YOLOv8** in Python. It covers the complete workflow — from dataset preparation and training to evaluation and real-time inference on images and videos.

It is suitable for learning computer vision concepts as well as building real-world safety monitoring systems.

---

## ✨ Features
- 🔄 Convert Pascal VOC (`.xml`) annotations to YOLO format  
- 📂 Split datasets into training and validation sets  
- 🧠 Train a custom YOLOv8 model  
- 📊 Evaluate model performance  
- 🖼️ Perform inference on images (local or URL)  
- 🎥 Run real-time video detection  

---

## 📁 Project Structure


├── 1)datasetconversion (1).py   # Convert VOC XML → YOLO format
├── 2)script_to_split (1).py    # Train/Validation dataset split
├── train_model (1).py          # Model training
├── eval_model (1).py           # Model evaluation
├── image_inference (1).py      # Image inference
├── video_inference (1).py      # Video inference
├── data.yaml                   # Dataset configuration
├── best.pt                     # Pretrained weights
├── try.py                      # Python environment check



> ⚠️ Note: Duplicate files without `(1)` exist. Use the scripts **with `(1)`**.

---

## ⚙️ Prerequisites
- Python 3.8+
- Required libraries:
  - `ultralytics`
  - `opencv-python`
  - `pillow`
  - `numpy`
  - `requests`

### Install Dependencies
```bash
pip install ultralytics opencv-python pillow numpy requests
```

---

## 📊 Dataset Preparation

1. Place your images in a folder (e.g., `images/`)
2. Place Pascal VOC `.xml` annotations in an `annotations/` folder
3. Update `base_path` and `class_mapping` in:

   ```
   1)datasetconversion (1).py
   ```
4. Run:

```bash
python "1)datasetconversion (1).py"
```

5. Update `base_path` in:

   ```
   2)script_to_split (1).py
   ```
6. Run:

```bash
python "2)script_to_split (1).py"
```

### ✅ Expected Structure


dataset/
├── train/
│   ├── images/
│   └── labels/
├── val/
│   ├── images/
│   └── labels/


---

## 🧾 Configure `data.yaml`

```yaml
path: C:/Users/asus/Downloads/dataset
train: train/images
val: val/images

names:
  0: With Helmet
  1: Without Helmet
```

---

## 🧠 Training

```bash
python "train_model (1).py"
```

📌 Outputs:


runs/train/helmet_detection/


📦 Final model:


helmet_detection_model.pt


---

## 📈 Evaluation

```bash
python "eval_model (1).py"
```

Ensure correct dataset and model paths are set in the script.

---

## 🖼️ Image Inference

```bash
python "image_inference (1).py"
```

Update:

* Model path
* Image path or URL

![Image Inference](tmpixtw2b5t.PNG)

---

## 🎥 Video Inference

```bash
python "video_inference (1).py"
```

Press **`q`** to exit.

---

## 📝 Notes

* Paths are currently hardcoded — consider using relative paths or CLI arguments
* Classes used:

  * `With Helmet`
  * `Without Helmet`
* Replace `best.pt` with your own trained weights if needed

---

## 🛠️ Troubleshooting

* ❌ `cv2.imshow` not working
  → Use image saving instead (headless systems)

* ❌ Training errors
  → Check `data.yaml` paths and dataset structure

* ❌ Missing labels
  → Ensure every image has a corresponding `.txt` file

---

## 💡 Future Improvements

* Add webcam/live detection
* Deploy as a web app (Flask/FastAPI)
* Integrate with surveillance systems

---

## 📌 License

This project is open-source and available for modification and use.

```
```
