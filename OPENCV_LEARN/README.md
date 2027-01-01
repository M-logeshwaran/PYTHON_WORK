<div align="center">

<img src="../assets/opencv_roadmap.svg" alt="OpenCV 8-Step Learning Roadmap" width="100%" />

</div>

# 👁 `OPENCV_LEARN/` — 8-Step OpenCV Basics Track

> **Navigation:** [← Repository Root](../README.md) • [Media Folder (`image_videos_used/`)](./image_videos_used/README.md) • [Capstone Project (`proj_1.py`)](../PROJECTS/OPENCV_PROJECT/README.md)

Hands-on beginner track imported from `PYTHON_OPENCV` (`BASICS` branch). Each script introduces one core computer-vision building block — by `STEP_8.py`, you know everything used inside [`PROJECTS/OPENCV_PROJECT/proj_1.py`](../PROJECTS/OPENCV_PROJECT/README.md)!

---

## 📚 Step-by-Step Guide

| Script | Lines | Concepts Learned | Key OpenCV / Python Calls |
| :--- | :---: | :--- | :--- |
| `STEP_1.py` | 33 | Reading & resizing images and video frames (`'d'` to quit) | `cv.imread`, `cv.VideoCapture`, `cv.resize` (`INTER_AREA`) |
| `STEP_2.py` | 36 | Blank canvas creation, slicing regions, drawing shapes & text | `np.zeros`, `cv.rectangle`, `cv.circle`, `cv.line`, `cv.putText` |
| `STEP_3.py` | 55 | **Slow Python loop** vs **fast NumPy boolean masking** recolor | `recolor()` (for-loops) vs `recolor1()` (vectorized mask) |
| `STEP_4.py` | 41 | Core image pipeline: grayscale, crop, blur, edge cascade, dilate | `cv.cvtColor`, `cv.GaussianBlur`, `cv.Canny`, `cv.dilate` |
| `STEP_5.py` | 44 | Video rotation (`90°` exact vs arbitrary angle `warpAffine`) + audio | `cv.rotate`, `cv.getRotationMatrix2D`, `cv.warpAffine`, `pygame.mixer` |
| `STEP_6.py` | 44 | Translating (shifting) video frames along X/Y + brightness tweak | `np.float32([[1,0,x],[0,1,y]])`, `cv.warpAffine`, `pygame.mixer` |
| `STEP_7.py` | 37 | Color-space conversions & BGR-to-RGB Matplotlib display | `BGR2GRAY`, `BGR2HSV`, `BGR2LAB`, `LAB2RGB`, `plt.imshow` |
| `STEP_8.py` | 42 | Finding & drawing contours on a blank canvas | `cv.GaussianBlur`, `cv.Canny`, `cv.findContours`, `cv.drawContours` |

---

## 🚨 Quick Fixes Before Running

- **Update sample file paths:** `STEP_1–8.py` currently reference personal Linux/Windows paths (`/home/loki/Pictures/...` or `C:\Users\Admin\OneDrive\Pictures\...`). Point them to `./image_videos_used/black_lake.jpg`, `./image_videos_used/wallpaperflare.com_wallpaper.jpg`, or `./image_videos_used/zenitsu.mp4`!
- **Tiny typo in `STEP_1.py` line 32:** `capture.realese()` → change to `capture.release()`.
- **Minor note in `STEP_7.py` line 22:** `lsv_img` currently calls `cv.COLOR_BGR2HSV` (same as line 26) — change to `cv.COLOR_BGR2HLS` if you want to compare HLS vs HSV.

```bash
pip install opencv-python numpy matplotlib pygame
python STEP_2.py    # Works immediately with zero external media files!
```
