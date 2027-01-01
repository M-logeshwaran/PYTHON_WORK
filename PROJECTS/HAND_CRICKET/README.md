# 🏏 `PROJECTS/HAND_CRICKET/` — CLI Hand Cricket Game

> **Navigation:** [← Repository Root](../../README.md) • [← `PROJECTS/`](../README.md)

Classic schoolyard **Hand Cricket (`0–6`)** played in the terminal against a randomized CPU opponent! Uses only Python's standard library (`random`).

---

## 📁 Files

| File | Lines | Purpose |
| :--- | :---: | :--- |
| `mini_hand_cricket.py` | ~192 | Full game source with toss choice (`BAT` or `BOWL`), `h_1st()`, `r_1st()`, `h_bat()`, and `h_bowl()` innings loops. |
| `hand_cricket_(op).txt` | ~101 | Saved sample gameplay output showing a complete match transcript. |

---

## 🚀 How to Play

```bash
python mini_hand_cricket.py
```

1. Pick **`BAT`** or **`BOWL`**.
2. Enter numbers from **`0` to `6`** each ball.
3. Matching the CPU's number gets the batter **OUT**; otherwise the runs are added to the score!

## 🔧 Ideas to Improve
- Validate inputs so typing letters or numbers outside `0–6` doesn't crash with `ValueError`.
- Add a best-of-3 series tracker or save high scores to a JSON file.
