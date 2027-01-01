<div align="center">

<img src="./assets/pyhub_hero.svg" alt="PYTHON_WORK Combined Banner" width="100%" />

# 🐍 PYTHON_WORK

**One unified home combining all `PYTHON_WORK` projects and `PYTHON_OPENCV` lessons into a single branch (`main1`).**

[![Python](https://img.shields.io/badge/Python-3.x-38bdf8?style=for-the-badge&logo=python&logoColor=white)](./PROJECTS/README.md)
[![OpenCV](https://img.shields.io/badge/OpenCV-8%20Steps%20%2B%201%20Project-4ade80?style=for-the-badge&logo=opencv&logoColor=white)](./OPENCV_LEARN/README.md)
[![Projects](https://img.shields.io/badge/Projects-7%20Runnable%20Apps-facc15?style=for-the-badge)](./PROJECTS/README.md)

[Quick Start](#-quick-start) • [What's Combined](#-what-was-combined) • [Architecture](#-architecture--visual-guides) • [Repository Map](#-repository-map) • [Improve & Extend](#-how-to-use--improve-it-for-yourself)

</div>

---

## What is this?
A beginner-friendly collection of **Python projects** and **OpenCV computer-vision lessons**, cleanly organized into two top-level folders on **`main1`**:

- **`PROJECTS/`**: 7 hands-on Python apps — CLI games (Hand Cricket, Snake, Tic-Tac-Toe), TCP socket multiplayer/monitoring tools (Online Tic-Tac-Toe, Electric Theft Detector), a MySQL DBMS manager, and a live webcam **Arrow Direction Detector**.
- **`OPENCV_LEARN/`**: an 8-step guided OpenCV progression (`STEP_1.py` → `STEP_8.py`) covering reading media, drawing, NumPy pixel masking, edge detection, rotation, translation, color spaces, and contours — plus sample images & video.

## Which folder do I need?
- I want to **play games, explore TCP sockets, or run Python apps** → [open `PROJECTS/`](./PROJECTS/README.md)
- I want to **learn OpenCV step-by-step from scratch** → [open `OPENCV_LEARN/`](./OPENCV_LEARN/README.md)
- I want the **live webcam arrow detector project** → [open `PROJECTS/OPENCV_PROJECT/`](./PROJECTS/OPENCV_PROJECT/README.md)

---

## ⚡ Quick Start

### Get the code
```bash
git clone https://github.com/M-logeshwaran/PYTHON_WORK.git
cd PYTHON_WORK
```

<details open>
<summary><b>Run pure-Python games (zero extra installs!)</b></summary>

```bash
python PROJECTS/HAND_CRICKET/mini_hand_cricket.py
python PROJECTS/SNAKE_GAME/snake_ver_3.py
python PROJECTS/TIC_TAC_TOE/tick_tack_toe.py
```
</details>

<details>
<summary><b>Install optional libraries for OpenCV, DBMS & Electric Theft Detect</b></summary>

```bash
# OpenCV lessons + Arrow Direction Detector:
pip install opencv-python numpy matplotlib pygame

# MySQL DBMS manager & Electric Theft Detector logging:
pip install mysql-connector-python pandas pygame
```
</details>

---

## 🌟 What Was Combined

Previously scattered across **5 separate branches** in two repositories, everything now lives together on **`PYTHON_WORK` (`main1`)**:

<img src="./assets/pyhub_map.svg" alt="Combined PYTHON_WORK Structure" width="100%" />

| Source Repo & Branch | New Location in `PYTHON_WORK` (`main1`) |
| :--- | :--- |
| `PYTHON_WORK` (`main2`) | [`PROJECTS/DBMS_PYTHON/`](./PROJECTS/DBMS_PYTHON/README.md), [`PROJECTS/HAND_CRICKET/`](./PROJECTS/HAND_CRICKET/README.md) |
| `PYTHON_WORK` (`main3`) | [`PROJECTS/ELECTRIC_THEFT_DETECT/`](./PROJECTS/ELECTRIC_THEFT_DETECT/README.md), [`PROJECTS/SNAKE_GAME/`](./PROJECTS/SNAKE_GAME/README.md), [`PROJECTS/TIC_TAC_TOE/`](./PROJECTS/TIC_TAC_TOE/README.md), [`PROJECTS/TIC_TAC_TOE_ONLINE/`](./PROJECTS/TIC_TAC_TOE_ONLINE/README.md) |
| `PYTHON_OPENCV` (`PROJ`) | [`PROJECTS/OPENCV_PROJECT/`](./PROJECTS/OPENCV_PROJECT/README.md) |
| `PYTHON_OPENCV` (`BASICS`) | [`OPENCV_LEARN/`](./OPENCV_LEARN/README.md) (`STEP_1.py`–`STEP_8.py` + `image_videos_used/`) |

*(Original source branches `main2`, `main3`, and repo `PYTHON_OPENCV` were left intact as backups.)*

---

## 🧱 Architecture & Visual Guides

### TCP Socket Networking Projects
<img src="./assets/socket_architecture.svg" alt="TCP Socket Architecture Diagram" width="100%" />

### OpenCV Learning Path (`STEP_1` → `proj_1.py`)
<img src="./assets/opencv_roadmap.svg" alt="OpenCV 8-Step Roadmap" width="100%" />

---

## 📂 Repository Map

```text
PYTHON_WORK/  (branch: main1)
├── README.md                                  ← You are here
├── assets/                                    ← 4 fresh animated SVGs ([README](./assets/README.md))
├── PROJECTS/                                  ← All 7 Python & CV apps ([README](./PROJECTS/README.md))
│   ├── DBMS_PYTHON/                           ← Interactive MySQL CLI manager ([README](./PROJECTS/DBMS_PYTHON/README.md))
│   ├── HAND_CRICKET/                          ← CLI Hand Cricket vs CPU ([README](./PROJECTS/HAND_CRICKET/README.md))
│   ├── ELECTRIC_THEFT_DETECT/                 ← TCP port 6000 power theft sim ([README](./PROJECTS/ELECTRIC_THEFT_DETECT/README.md))
│   │   └── SOUND/                             ← Alarm MP3 files ([README](./PROJECTS/ELECTRIC_THEFT_DETECT/SOUND/README.md))
│   ├── SNAKE_GAME/                            ← 3 evolving CLI Snake versions ([README](./PROJECTS/SNAKE_GAME/README.md))
│   ├── TIC_TAC_TOE/                           ← Local N×N Tic-Tac-Toe ([README](./PROJECTS/TIC_TAC_TOE/README.md))
│   ├── TIC_TAC_TOE_ONLINE/                    ← TCP port 5000 multiplayer game ([README](./PROJECTS/TIC_TAC_TOE_ONLINE/README.md))
│   │   └── TIC_COMMON_CLIENT/                 ← Unified client/server refactor ([README](./PROJECTS/TIC_TAC_TOE_ONLINE/TIC_COMMON_CLIENT/README.md))
│   └── OPENCV_PROJECT/                        ← Live webcam arrow detector ([README](./PROJECTS/OPENCV_PROJECT/README.md))
└── OPENCV_LEARN/                              ← 8-step OpenCV track ([README](./OPENCV_LEARN/README.md))
    ├── STEP_1.py .. STEP_8.py
    └── image_videos_used/                     ← Sample .jpg & .mp4 media ([README](./OPENCV_LEARN/image_videos_used/README.md))
```

---

## 🔧 How to Use & Improve It for Yourself

- **Fix hardcoded media/audio paths:** Several learning scripts (`STEP_1–8.py`, `app_hub.py`) point to local Windows/Linux paths. Replace them with relative paths pointing to `OPENCV_LEARN/image_videos_used/` and `PROJECTS/ELECTRIC_THEFT_DETECT/SOUND/`.
- **Upgrade credentials:** Move MySQL passwords (`root`/`root123` in `app_hub.py`) into environment variables (e.g., `os.environ.get("MYSQL_PASSWORD")`).
- **Level up the games:** Add curses/Pygame GUIs, scoreboards, or AI minimax opponents on top of `SNAKE_GAME`, `HAND_CRICKET`, and `TIC_TAC_TOE`.
- **Extend the Arrow Detector:** Feed `DirectionArrow()` output from `proj_1.py` into a robot/game controller over serial or ROS 2 topics!
