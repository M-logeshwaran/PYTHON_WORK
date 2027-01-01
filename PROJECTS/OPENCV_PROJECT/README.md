<div align="center">

<img src="../../assets/opencv_roadmap.svg" alt="OpenCV Learning Path to Arrow Detector" width="100%" />

</div>

# 🎯 `PROJECTS/OPENCV_PROJECT/` — Live Webcam Arrow Direction Detector

> **Navigation:** [← Repository Root](../../README.md) • [← `PROJECTS/`](../README.md) • [Learn First (`OPENCV_LEARN/`)](../../OPENCV_LEARN/README.md)

Real-time **OpenCV** webcam application (`proj_1.py`, moved from `PYTHON_OPENCV` `PROJ` branch) that detects arrow shapes inside a green Region of Interest (ROI) and labels which way they point: **`LEFT`**, **`RIGHT`**, **`UP`**, or **`DOWN`**.

---

## 🧠 How `proj_1.py` Works

```mermaid
flowchart LR
    CAM["Webcam VideoCapture(0)"] --> ROI["Resize (0.6×) & Crop ROI\n[100:350, 100:650]"]
    ROI --> GRAY["Grayscale"]
    GRAY --> CANNY["Canny Edges (125, 175)"]
    CANNY --> CT["findContours()\narea > 1000 & approx ≥ 6"]
    CT --> DIR["DirectionArrow(ct)\nTip = farthest contour point from box center"]
    DIR --> OUT["Draw Box & Label\nLEFT / RIGHT / UP / DOWN"]
```

### Core Function: `DirectionArrow(ct)`
1. Computes the bounding-box center `(cx, cy)`.
2. Scans every contour point to find the **farthest point (`tip`)** — on an arrow, that's the arrowhead tip!
3. Compares `|tip.x - cx|` vs `|tip.y - cy|` and signs to output `"LEFT"`, `"RIGHT"`, `"UP"`, or `"DOWN"`.

## 🚀 How to Run
```bash
pip install opencv-python numpy
python proj_1.py
# Hold a printed/drawn arrow inside the green rectangle. Press 'd' to quit.
```

## 🔧 Ideas to Improve
- Add `cv.GaussianBlur` before `cv.Canny` for cleaner edges under noisy indoor lighting.
- Send the detected direction over serial/TCP/ROS 2 to steer a rover or game character!
