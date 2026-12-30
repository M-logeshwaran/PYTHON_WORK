<p align="center">
  <img src="./assets/banner.svg" alt="PYTHON_WORK Animated Banner" width="100%" />
</p>

# PYTHON_WORK
## Python Database Systems, Socket Networking, IoT Simulation & Games

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB.svg?style=flat-square&logo=python)](https://python.org)
[![Database](https://img.shields.io/badge/MySQL-Connector-4479A1.svg?style=flat-square&logo=mysql)](https://www.mysql.com/)
[![Networking](https://img.shields.io/badge/Networking-TCP_Sockets_JSON-22C55E.svg?style=flat-square)](#5-main3-branch--networking-iot--games)
[![Branches](https://img.shields.io/badge/Branches-main1_%7C_main2_%7C_main3-38BDF8.svg?style=flat-square)](#3-branch--repository-structure)

---

## Table of Contents
1. [Executive Summary](#1-executive-summary)
2. [System Architecture](#2-system-architecture)
3. [Branch & Repository Structure](#3-branch--repository-structure)
4. [main2 Branch — DBMS & Hand Cricket](#4-main2-branch--dbms--hand-cricket)
5. [main3 Branch — Networking, IoT & Games](#5-main3-branch--networking-iot--games)
6. [Socket Communication Flow Diagrams](#6-socket-communication-flow-diagrams)
7. [Installation & Quick Start](#7-installation--quick-start)
8. [Status & License](#8-status--license)

---

## 1. Executive Summary

**PYTHON_WORK** is a collection of practical Python applications spanning **MySQL database administration**, **TCP socket-based multiplayer gaming**, **simulated power-grid electric theft detection with audio alerts**, and **classic terminal games**.

> **Note:** The repository's default branch is **`main1`** (documentation hub), while projects live on **`main2`** and **`main3`**.

<p align="center">
  <img src="./assets/architecture.svg" alt="PYTHON_WORK Animated Architecture" width="100%" />
</p>

---

## 2. System Architecture

```mermaid
flowchart TD
    subgraph MAIN1 ["branch: main1 (Docs Hub)"]
        R["README.md + assets/"]
    end

    subgraph MAIN2 ["branch: main2 (Database & Mini-Game)"]
        DBMS["DBMS_PYTHON/
dbms-python-project.py (492L)
MySQL + CSV CLI"]
        HC["HAND_CRICKET/
mini_hand_cricket.py (192L)"]
    end

    subgraph MAIN3 ["branch: main3 (Sockets, IoT Sim & Games)"]
        ETD["ELECTRIC_THEFT_DETECT/
main_hub.py -> sub_hub.py -> app_hub.py
+ SOUND/*.mp3"]
        TTT_O["TIC_TAC_TOE_ONLINE/
server.PY <-> client_1.PY / client_2.PY
+ TIC_COMMON_CLIENT/"]
        TTT["TIC_TAC_TOE/
tick_tack_toe.py (164L)"]
        SNK["SNAKE_GAME/
snake.py -> snake_ver_2.py -> snake_ver_3.py"]
    end

    R --> MAIN2 & MAIN3
```

---

## 3. Branch & Repository Structure

```text
PYTHON_WORK/
├── [branch: main1] (Default Branch)
│   ├── README.md                                   # Master documentation hub
│   └── assets/
│       ├── banner.svg                              # Animated UI hero banner
│       └── architecture.svg                        # Animated multi-project diagram
│
├── [branch: main2]
│   ├── DBMS_PYTHON/
│   │   ├── README.md
│   │   ├── dbms-python-project.py                  # Full MySQL CLI tool (492 lines)
│   │   └── dbms-python-project_(out_put).py        # Recorded terminal session output
│   └── HAND_CRICKET/
│       ├── README.md
│       ├── mini_hand_cricket.py                    # Player vs Computer CLI game (192 lines)
│       └── hand_cricket_(op).py                    # Recorded terminal session output
│
└── [branch: main3]
    ├── ELECTRIC_THEFT_DETECT/
    │   ├── README.md
    │   ├── main_hub.py                             # Primary power feeder simulator (74 lines)
    │   ├── sub_hub.py                              # Substation / consumer node (54 lines)
    │   ├── app_hub.py                              # Central monitor & Pandas logger (99 lines)
    │   └── SOUND/ (THEFT_SOUND.mp3, Wire.mp3, nothing)
    ├── SNAKE_GAME/
    │   ├── README.md
    │   ├── snake.py                                # Version 1: Fixed 6x6 grid (130 lines)
    │   ├── snake_ver_2.py                          # Version 2: Dynamic grid size (131 lines)
    │   └── snake_ver_3.py                          # Version 3: Refactored game loop (106 lines)
    ├── TIC_TAC_TOE/
    │   ├── README.md
    │   └── tick_tack_toe.py                        # Local OOP 2-player game (164 lines)
    └── TIC_TAC_TOE_ONLINE/
        ├── README.md
        ├── server.PY                               # Dedicated TCP game server (263 lines)
        ├── client_1.PY / client_2.PY               # Player 1 & 2 clients
        └── TIC_COMMON_CLIENT/
            ├── Read_me.md
            ├── common_server.py                    # Unified socket server (256 lines)
            └── common_client_.py                   # Reusable player client (189 lines)
```

---

## 4. `main2` Branch — DBMS & Hand Cricket

| Project Folder | Primary File | Lines | Dependencies | Key Capabilities |
| :--- | :--- | :---: | :--- | :--- |
| `DBMS_PYTHON/` | `dbms-python-project.py` | 492 | `mysql-connector-python`, `csv` | Interactive terminal DBMS: show/create databases, tables, CRUD queries, CSV export |
| `HAND_CRICKET/` | `mini_hand_cricket.py` | 192 | `random` (stdlib) | Full toss, batting/bowling innings, score tracking against computer AI |

---

## 5. `main3` Branch — Networking, IoT & Games

| Project Folder | Key Files | Dependencies | Key Capabilities |
| :--- | :--- | :--- | :--- |
| `ELECTRIC_THEFT_DETECT/` | `main_hub.py`, `sub_hub.py`, `app_hub.py` | `socket`, `pandas`, `datetime`, `random` | Multi-hub TCP simulation comparing power sent vs. received to flag theft with MP3 sound alerts |
| `TIC_TAC_TOE_ONLINE/` | `server.PY`, `client_1.PY`, `client_2.PY`, `common_server.py`, `common_client_.py` | `socket`, `json`, `random` | Client-server multiplayer Tic-Tac-Toe with JSON message framing and turn synchronization |
| `TIC_TAC_TOE/` | `tick_tack_toe.py` | stdlib | OOP `player` class local 2-player terminal Tic-Tac-Toe |
| `SNAKE_GAME/` | `snake.py`, `snake_ver_2.py`, `snake_ver_3.py` | `random` | Iterative OOP evolution from fixed 6×6 board to customizable grid size |

---

## 6. Socket Communication Flow Diagrams

```mermaid
sequenceDiagram
    autonumber
    participant Main as main_hub.py (Feeder)
    participant Sub as sub_hub.py (Consumer)
    participant App as app_hub.py (Monitor)

    Main->>App: Send generated power reading (TCP)
    Sub->>App: Send consumed power reading (TCP)
    App->>App: Compare delta & timestamp via Pandas
    App-->>App: Trigger SOUND/THEFT_SOUND.mp3 if anomaly detected
```

---

## 7. Installation & Quick Start

```bash
git clone https://github.com/M-logeshwaran/PYTHON_WORK.git
cd PYTHON_WORK

# Branch main2: DBMS & Hand Cricket
git checkout main2
pip install mysql-connector-python
python DBMS_PYTHON/dbms-python-project.py
python HAND_CRICKET/mini_hand_cricket.py

# Branch main3: Electric Theft Detection & Online Tic-Tac-Toe
git checkout main3
pip install pandas
python ELECTRIC_THEFT_DETECT/app_hub.py   # start monitor first
python TIC_TAC_TOE_ONLINE/TIC_COMMON_CLIENT/common_server.py
```

---

## 8. Status & License
> [!NOTE]
> Maintained by **M-logeshwaran** as part of a personal Python engineering and networking archive.
