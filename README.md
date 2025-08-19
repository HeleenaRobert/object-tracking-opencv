
# 🎯 Object Tracking with OpenCV DNN

![Object Tracking Banner](assets/banner.png)

[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green)](https://opencv.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Made with Love](https://img.shields.io/badge/Made%20with-%E2%9D%A4-lightpink)
[![By HeleenaRobert](https://img.shields.io/badge/By-HeleenaRobert-purple?logo=github)](https://github.com/HeleenaRobert)

---

> Track objects in real-time using multiple OpenCV legacy trackers.

This project demonstrates object tracking through a layered approach:

- A basic single-tracker demo
- Tracker-specific test modules
- Side-by-side multi-tracker comparison

---

## ✨ Key Features

- 📦 Modular tracker scripts (CSRT, KCF, BOOSTING, etc.)
- 🎥 Video output with bounding boxes & FPS overlays
- 📊 Visual comparison of tracker performance
- ⚙️ Easy to extend with new videos or trackers

---

## 🏡 Folder Structure

```Structure
object-tracking-opencv/
│ 
├── assets/
│   ├── banner.png
│   └── sample_output.png
│
├── main/                          # Initial Demo & Tracker Comparison
│   ├── intro_demo.py
│   └── comparison.py
│ 
├── trackers/                      # Different types of trackers
│   ├── boosting_tracker.py
│   ├── csrt_tracker.py
│   ├── kcf_tracker.py
│   ├── medianflow_tracker.py
│   ├── mil_tracker.py
│   ├── mosse_tracker.py
│   └── tld_tracker.py
│ 
├── utils/
│   └── helper_functions.py
│ 
├── input/                        ← place input .mp4 videos here
│   └── race_car.mp4
│ 
├── output/                       ← auto-saves results
│   ├── comparison_output.mp4     (More demo videos are available in releases)        
│   └── kcf_output.mp4
│ 
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🚀 How It Works

### 🔹 Single Tracker Demo

```bash
python main/intro_demo.py
```

### 🔹 Tracker-Specific Run

```bash
python trackers/csrt_tracker.py
```

### 🔹 Multi-Tracker Comparison

```bash
python main/comparison.py
```

Results will be saved inside the `output/` folder as `.mp4` videos.

---

## 📋 Tracker Modules Available

- BOOSTING
- CSRT
- KCF
- MEDIANFLOW
- MIL
- MOSSE
- TLD

All use OpenCV’s `cv2.legacy` API and run in real-time.

---

## 🔢 Tracker Comparison Table

| Tracker       | 🔁 Speed     | 🎯 Accuracy  | ⚖️ Robustness | 📌 Best For                         | Notes |
|---------------|--------------|--------------|----------------|-------------------------------------|-------|
| **BOOSTING**  | 🟠 Slow       | 🔴 Low        | 🔴 Weak         | Basic demos, low-demand tasks       | Based on AdaBoost; outdated |
| **MIL**       | 🟡 Medium     | 🟡 Medium     | 🟡 Okay         | Less jittery than BOOSTING          | Handles occlusion better than BOOSTING |
| **KCF**       | 🟢 Fast       | 🟢 Good       | 🟠 Not for scale changes | High-speed, consistent tracking     | Efficient but fails on scale/rotation |
| **TLD**       | 🔴 Very Slow  | 🟡 Medium     | 🟠 Fragile      | Academic experiments                | Learns online, prone to drift |
| **MEDIANFLOW**| 🟡 Medium     | 🟢 High       | 🔴 Weak on occlusion | Short sequences with smooth motion | Fails on fast motion |
| **MOSSE**     | 🟢⚡ Fastest   | 🟠 Lower      | 🟠 Fragile      | Real-time apps, fast motion         | Great FPS, low robustness |
| **CSRT**      | 🔴 Slowest    | 🟢✅ Best      | 🟢 Strong        | High accuracy tasks, low-FPS OK     | Most accurate, but slowest |

📌 Tracker comparison is based on documented benchmarks, developer experience, and OpenCV literature

---

## 📦 Installation

```bash
pip install -r requirements.txt
```

---

## 🖼 Output Examples

> “From bounding boxes to beauty — watch your object come alive through tracking.”
![output_sample](assets/sample_output.png)

---

### Sample Demos (click to download)

- [KCF Demo](output/kcf_output.mp4)
- [Comparison Demo](output/comparison_output.mp4)

👉 More demo videos are available in the [Releases](https://github.com/HeleenaRobert/object-tracking-opencv/releases/tag/v1.0-demos).

---

## 📄 License

[MIT License](LICENSE) © 2025 Heleena Robert.  
You’re free to use, modify, and share with ❤️

---

## 👩‍💻 Author

**Heleena Robert**  
[GitHub](https://github.com/HeleenaRobert)
