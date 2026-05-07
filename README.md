# Face_Recognition_Attendance_System

![image alt](https://github.com/yashkatkamwar24/Face_Recognition_Attendance_System/blob/5dd6cf16ec474090e3de9e8b31c5c0a1e068f7d3/Screenshot%202026-04-21%20221435.png)

To make your GitHub repository stand out, you need a README that explains not just *how* to run the code, but *how the logic works*. This is especially important for AI and Computer Vision projects.

Here is a comprehensive, professional-grade README. Simply copy and paste this into your `README.md` file.

---

# 🤖 Face Recognition Attendance System

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)](https://opencv.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An automated solution for tracking attendance using Biometric Facial Recognition. This system captures video frames in real-time, identifies users based on a pre-encoded database, and logs their entry into a timestamped CSV file.

---

## 📖 Table of Contents
1. [Overview](#overview)
2. [How It Works (Logic Flow)](#how-it-works-logic-flow)
3. [Key Algorithms](#key-algorithms)
4. [Installation](#installation)
5. [Usage](#usage)
6. [Data Storage](#data-storage)

---

## 🌟 Overview
Traditional attendance systems (manual registers or ID cards) are prone to proxy attendance and manual errors. This system provides:
* **Touchless Interface:** Hygiene-friendly and fast.
* **High Accuracy:** Powered by Deep Learning models.
* **Instant Logging:** No manual data entry required.

---

## 🧠 How It Works (Logic Flow)

The system operates in three distinct phases:

### Phase 1: Image Encoding
When the script starts, it scans the `Training_images/` folder. It converts each image into a set of **128 technical measurements** (facial embeddings). 
* *Why?* Computers don't "see" faces; they see numbers. These numbers represent distances between eyes, nose shape, and jawline.

### Phase 2: Face Detection & Comparison
1.  **Capture:** The webcam captures a frame.
2.  **Locate:** The `Haarcascade` or `HOG` algorithm finds where the face is in the frame.
3.  **Compare:** The system generates embeddings for the "live" face and compares them against the stored database using **Euclidean Distance**.
4.  **Match:** If the distance is low (e.g., less than 0.6), a match is confirmed.

### Phase 3: Attendance Logging
Once a match is found, the system checks the `Attendance.csv` file. To prevent duplicate entries for the same person in a single session, it checks if the user was already marked present within a specific time window before appending a new row.

---

## 🔬 Key Algorithms

### 1. HOG (Histogram of Oriented Gradients)
Used to find faces in an image by looking at the direction of light/dark gradients. This makes detection robust regardless of lighting conditions.

### 2. Deep Metric Learning
The system uses a pre-trained **ResNet-34** network. Instead of classifying a face, it maps the face to a 128-dimensional vector space where faces of the same person are near each other.

### 3. Haarcascade Classifiers
(If using `haarcascade_frontalface_default.xml`) A machine learning object detection algorithm used to identify specific features (eyes, nose, mouth) quickly in real-time video.

---

## 🛠️ Installation

### Prerequisites
* **Python 3.10+**
* **C++ Build Tools:** Required for the `dlib` library (the engine behind face recognition).

### Setup
```bash
# Install required libraries
pip install opencv-python
pip install numpy
pip install face-recognition
pip install pandas
```

---

## 🖥️ Usage

1.  **Organize Images:** Create a folder named `Images` and add `.jpg` or `.png` files. 
    * *Tip:* Name the file exactly how you want it to appear in the attendance log (e.g., `John_Doe.jpg`).
2.  **Execution:**
    ```bash
    python main.py
    ```
3.  **Interaction:** * The system will draw a bounding box around recognized faces.
    * Press **'q'** to terminate the program.

---

## 📊 Data Storage
Attendance is saved in a standard `CSV` format, which can be opened in Excel or Google Sheets.

| Name | Time | Date |
| :--- | :--- | :--- |
| Yash | 10:30:05 | 2024-05-20 |
| Alice | 10:31:12 | 2024-05-20 |

---

## 🛡️ Troubleshooting
* **Low FPS:** If the video is laggy, reduce the frame size in the code using `cv2.resize()`.
* **Not Recognizing:** Ensure the training images are clear, front-facing, and well-lit.
* **Dlib Error:** Ensure you have installed CMake (`pip install cmake`).

---

Would you like me to add a section explaining a specific part of your code, such as the `findEncodings` function or the `markAttendance` logic?
