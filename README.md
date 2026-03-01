# 🤖 Real-Time AI Object Detection System using Flask & YOLOv8

## 📌 Project Overview

This project is a **Real-Time Object Detection Web Application** built using **Flask, YOLOv8, and OpenCV**.
It allows users to upload **images, videos, and use live webcam streaming** to detect objects using a deep learning model.

The system performs **real-time detection**, displays **bounding boxes, object names, confidence scores**, and maintains a **history of detections**.

This project demonstrates the integration of:

* Deep Learning
* Computer Vision
* REST API
* Real-Time Streaming
* Web Development

---

## 🎯 Features

✅ Image Upload Detection
✅ Video Upload with Live Detection
✅ Live Webcam Detection in Browser
✅ Object Count Display
✅ Confidence Score
✅ Detection History
✅ Modern Responsive UI
✅ Real-Time Streaming using Flask

---

## 🧠 Technologies Used

| Technology           | Purpose                    |
| -------------------- | -------------------------- |
| Flask                | Backend Web Framework      |
| YOLOv8               | Object Detection Model     |
| OpenCV               | Image and Video Processing |
| Python               | Programming Language       |
| HTML, CSS, Bootstrap | Frontend                   |
| JSON                 | History Storage            |

---

## 🧠 Deep Learning Model

This project uses:

**YOLOv8 Nano (yolov8n.pt)**

Advantages:

* Fast
* Accurate
* Lightweight
* Real-time detection

---

## 📂 Project Structure

```
object-detection-advanced/

│── app.py
│── webcam.py
│── requirements.txt
│── README.md

│── model/
│     └── yolov8n.pt

│── utils/
│     └── detector.py

│── static/
│     ├── uploads/
│     ├── results/
│     ├── videos/
│     └── styles.css

│── templates/
│     ├── index.html
│     ├── result.html
│     ├── history.html
│     └── video_live.html

│── history/
      └── history.json
```

---

## ⚙️ Installation

### Step 1: Clone Project

```
git clone https://github.com/yourusername/object-detection.git
```

---

### Step 2: Install Requirements

```
pip install -r requirements.txt
```

---

### Step 3: Run Project

```
python app.py
```

---

### Step 4: Open Browser

```
http://127.0.0.1:5000
```

---

## 🖥️ How It Works

### Image Detection

* User uploads image
* YOLO detects objects
* Displays results

---

### Video Detection

* User uploads video
* Frames processed live
* Detection shown in browser

---

### Webcam Detection

* Webcam connected
* Live object detection
* Real-time display

---

## 📊 Example Output

Detected Objects:

```
Person : 3
Mobile : 1
Bottle : 2
```

---

## 🎓 Learning Outcomes

Through this project, the following concepts were learned:

* Object Detection using YOLOv8
* Flask Web Development
* Real-Time Video Streaming
* Model Integration
* Computer Vision Deployment

---

## 🚀 Future Improvements

* Deploy on Cloud
* Add Login System
* Save Detection Reports
* Mobile Support

---

## 👨‍💻 Author

**Name:** Abhay BS
**Course:** BE in Artificial Intelligence and Machine Learning
**College:** Dr. Ambedkar Institute of Technology

---

## 📌 Conclusion

This project successfully demonstrates how deep learning models like YOLOv8 can be integrated with web applications to perform real-time object detection.

It provides practical experience in AI deployment and real-time systems.

---

## ⭐ Acknowledgment

Thanks to:

* Ultralytics YOLOv8
* Flask Community
* OpenCV
* Faculty and Mentors

---
