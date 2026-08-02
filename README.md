# 🖐️ Hand Detector using MediaPipe Tasks API

A real-time hand detection application built with **Python**, **OpenCV**, and the latest **MediaPipe Tasks API**. This project detects hand landmarks from a webcam and serves as a foundation for building gesture recognition, virtual mouse, finger counting, air drawing, and other computer vision applications.

---

## 📷 Demo

> Add a screenshot or GIF here after finishing the project.

Example:

```
📷 Webcam
        │
        ▼
MediaPipe Hand Landmarker
        │
        ▼
21 Hand Landmarks
        │
        ▼
Draw Skeleton & Landmarks
```

---

# ✨ Features

- 🖐️ Real-time hand detection
- 🤚 Detect up to **2 hands**
- 🎯 Detect **21 hand landmarks**
- 🦴 Draw hand skeleton
- 🎥 Webcam support
- ⚡ Built using the latest **MediaPipe Tasks API**
- 💻 Easy to extend for Computer Vision projects

---

# 📂 Project Structure

```text
handetector/
│
├── .venv/
│
├── hand_landmarker.task      # MediaPipe AI Model
├── hand_tracking.py          # Main Program
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 🛠 Requirements

- Python **3.13.x** (Recommended)
- OpenCV
- MediaPipe 1.x
- MediaPipe Hand Landmarker Model

---

# 🚀 Installation

## 1. Install Python

Download Python **3.13.x**

During installation, make sure to enable:

- ✅ Add Python to PATH
- ✅ Install launcher (py)

Verify the installation:

```bash
py --version
```

Expected output:

```text
Python 3.13.x
```

---

## 2. Clone Repository

```bash
git clone https://github.com/yourusername/handetector.git

cd handetector
```

---

## 3. Create Virtual Environment

```bash
py -3.13 -m venv .venv
```

---

## 4. Activate Virtual Environment

### Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

If successful:

```text
(.venv)
```

---

## 5. Upgrade pip

```bash
python -m pip install --upgrade pip
```

---

## 6. Install Dependencies

```bash
python -m pip install opencv-python mediapipe
```

or

```bash
pip install -r requirements.txt
```

---

## 7. Download the AI Model

This project uses the **MediaPipe Hand Landmarker** model.

Download:

`hand_landmarker.task`

Then place it in the project root:

```text
handetector/
│
├── hand_landmarker.task
├── hand_tracking.py
```

---

## 8. Select Python Interpreter

Open your editor.

Press:

```text
Ctrl + Shift + P
```

Search:

```text
Python: Select Interpreter
```

Select:

```text
.venv\Scripts\python.exe
```

---

## 9. Run the Project

```bash
python hand_tracking.py
```

If everything is installed correctly, the webcam will open automatically.

Press **Q** to quit.

---

# 📦 Generate requirements.txt

To save installed libraries:

```bash
python -m pip freeze > requirements.txt
```

Install later:

```bash
python -m pip install -r requirements.txt
```

---

# 📌 How It Works

1. Open the webcam using OpenCV.
2. Convert each frame from **BGR** to **RGB**.
3. Create a `MediaPipe Image`.
4. Pass the image into the **Hand Landmarker**.
5. Detect hand landmarks.
6. Draw landmarks and hand connections.
7. Display the processed frame in real-time.

---

# 🔧 Technologies

- Python
- OpenCV
- MediaPipe Tasks API
- Computer Vision

---

# 🚀 Future Improvements

This project will be expanded into:

- ✋ Finger Counter
- 🖱 Virtual Mouse
- ✍ Air Drawing
- 🎮 Gesture Controller
- 📱 Sign Language Recognition
- 🎵 Volume Controller
- 💡 Brightness Controller

---

# 👨‍💻 Author

**Ahmad Nur**

Computer Engineering Student  
Universitas Negeri Makassar

GitHub:
https://github.com/ahmadnurz

---

# ⭐ Support

If you found this project useful, don't forget to leave a ⭐ on this repository.

Happy Coding! 🚀
