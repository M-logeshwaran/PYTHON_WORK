<div align="center">

<img src="../../assets/socket_architecture.svg" alt="TCP Socket Architecture" width="100%" />

</div>

# ⚡ `PROJECTS/ELECTRIC_THEFT_DETECT/` — Power Theft Detection Simulator

> **Navigation:** [← Repository Root](../../README.md) • [← `PROJECTS/`](../README.md) • [Alarm Audio (`SOUND/`)](./SOUND/README.md)

Simulates a **3-node electrical grid monitor** over **TCP port `6000`**: a central `main_hub` simulates incoming voltage, a `sub_hub` reports received voltage/wire status, and `app_hub` detects discrepancies, logs incidents to **MySQL**, and plays an **MP3 alarm** via `pygame.mixer`.

---

## 📁 File Breakdown

| File / Folder | Lines | Role |
| :--- | :---: | :--- |
| `main_hub.py` | ~74 | TCP server bound to `0.0.0.0:6000` (`main_hub` class) generating grid voltage readings. |
| `sub_hub.py` | ~54 | Substation client connecting to `<server_ip>:6000` reporting received voltage & line status. |
| `app_hub.py` | ~99 | Monitoring app connecting to `<server_ip>:6000`, logging **`THEFT`** & **`WIRE`** tables to MySQL (`database="loki"`), formatting with `pandas`, and triggering MP3 alarms. |
| [`SOUND/`](./SOUND/README.md) | 2 MP3s | `THEFT_SOUND.mp3` & `Wire.mp3` alert audio files. |

---

## 🚀 How to Run (3 Terminals)

```bash
pip install mysql-connector-python pandas pygame

# Terminal 1 (Server):
python main_hub.py

# Terminal 2 (Substation Client — enter server IP, e.g. 127.0.0.1):
python sub_hub.py

# Terminal 3 (Monitor & Alarm App — enter server IP, e.g. 127.0.0.1):
python app_hub.py
```

---

## 🚨 Things to Update Before Running on Your PC

- **Audio paths in `app_hub.py`:** Replace `C:\Users\Admin\OneDrive\Pictures\THEFT_SOUND.mp3` and `Wire.mp3` with `./SOUND/THEFT_SOUND.mp3` and `./SOUND/Wire.mp3`.
- **MySQL settings in `app_hub.py`:** Update `user="root"`, `passwd="root123"`, and `database="loki"` to match your local MySQL setup (or load from environment variables).
