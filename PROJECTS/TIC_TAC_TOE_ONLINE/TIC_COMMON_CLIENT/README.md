# 🤝 `PROJECTS/TIC_TAC_TOE_ONLINE/TIC_COMMON_CLIENT/` — Unified Client Refactor

> **Navigation:** [← Repository Root](../../../README.md) • [← `TIC_TAC_TOE_ONLINE/`](../README.md)

The cleaner, single-client upgrade of `TIC_TAC_TOE_ONLINE`: instead of maintaining two separate client files (`client_1.PY` and `client_2.PY`), both players run **`common_client_.py`** and the server assigns each `player_id` dynamically!

| File | Lines | Purpose |
| :--- | :---: | :--- |
| `common_server.py` | ~256 | TCP server (`0.0.0.0:5000`) assigning player IDs & synchronizing JSON board updates |
| `common_client_.py` | ~189 | Shared client script supporting either player via `board_selection(player_id)` and `your_turn_logic` |

## 🚀 How to Run
```bash
# Terminal 1:
python common_server.py

# Terminal 2 & Terminal 3 (both players run the exact same file!):
python common_client_.py
```
