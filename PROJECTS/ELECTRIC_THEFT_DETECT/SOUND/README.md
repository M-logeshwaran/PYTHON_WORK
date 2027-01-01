# 🔊 `PROJECTS/ELECTRIC_THEFT_DETECT/SOUND/` — Alarm Audio Assets

> **Navigation:** [← Repository Root](../../../README.md) • [← `ELECTRIC_THEFT_DETECT/`](../README.md)

MP3 sound clips triggered by `pygame.mixer` inside [`../app_hub.py`](../README.md) when an anomaly is detected.

| File | Size | Triggered When |
| :--- | :---: | :--- |
| `THEFT_SOUND.mp3` | ~65.7 KB | Voltage mismatch indicates potential electricity theft |
| `Wire.mp3` | ~62.3 KB | Wire tamper / fault report received from `sub_hub.py` |
| `nothing` | 1 byte | Legacy empty placeholder file |

*(Tip: Point `app_hub.py` at `"SOUND/THEFT_SOUND.mp3"` and `"SOUND/Wire.mp3"` instead of absolute Windows paths so alarms work on any PC!)*
