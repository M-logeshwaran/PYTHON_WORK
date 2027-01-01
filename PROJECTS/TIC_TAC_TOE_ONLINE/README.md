<div align="center">

<img src="../../assets/socket_architecture.svg" alt="Online Tic-Tac-Toe TCP Socket Architecture" width="100%" />

</div>

# 🌐 `PROJECTS/TIC_TAC_TOE_ONLINE/` — Multiplayer TCP Tic-Tac-Toe

> **Navigation:** [← Repository Root](../../README.md) • [← `PROJECTS/`](../README.md) • [Unified Version (`TIC_COMMON_CLIENT/`)](./TIC_COMMON_CLIENT/README.md)

Two-player **networked Tic-Tac-Toe** using Python `socket` + **`json`** messages over **TCP port `5000`**. Supports dynamic board size selection (`board_selection()`) right inside the multiplayer handshake!

---

## 📁 Files & Refactor

| Item | Lines | Purpose |
| :--- | :---: | :--- |
| `server.PY` | ~263 | TCP server bound to `0.0.0.0:5000` managing players, board state, turn sync, and win/draw checks. |
| `client_1.PY` | ~143 | Dedicated Player 1 client connecting to `<server_ip>:5000`. |
| `client_2.PY` | ~140 | Dedicated Player 2 client connecting to `<server_ip>:5000`. |
| [`TIC_COMMON_CLIENT/`](./TIC_COMMON_CLIENT/README.md) | 2 scripts | **Improved refactor:** replaces separate `client_1`/`client_2` scripts with a **single unified client** (`common_client_.py`) + `common_server.py`. |

---

## 🚀 How to Run (3 Terminals)

```bash
# Terminal 1 (Server):
python server.PY

# Terminal 2 (Player 1 — enter 127.0.0.1 for local or server LAN IP):
python client_1.PY

# Terminal 3 (Player 2 — enter same server IP):
python client_2.PY
```

> **Tip:** Prefer [`TIC_COMMON_CLIENT/`](./TIC_COMMON_CLIENT/README.md) so both players simply run the exact same client script! Note the uppercase `.PY` extension on Linux systems (case-sensitive).
