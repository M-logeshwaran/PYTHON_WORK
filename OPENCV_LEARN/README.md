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

## 🚀 How to Run

```bash
pip install -r ../requirements.txt
python STEP_2.py    # Works immediately with zero external media files!
```

> **Note:** Scripts load media relative to `OPENCV_LEARN/image_videos_used/` automatically. `STEP_5.py` and `STEP_6.py` play `audio1.mp3` only if present.
