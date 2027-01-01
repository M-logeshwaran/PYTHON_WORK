# 🐍 `PROJECTS/SNAKE_GAME/` — CLI Snake (3 Iterative Versions)

> **Navigation:** [← Repository Root](../../README.md) • [← `PROJECTS/`](../README.md)

Terminal-based **Snake game** written with **pure Python** (`random` only — zero installs needed!), preserved across 3 iterations showing clean OOP progression.

| File | Lines | What Changed |
| :--- | :---: | :--- |
| `snake.py` | ~130 | **v1:** Initial `snake` class with fixed `6×6` board (`full()`, `display()`, `move()`, `g_food()`, `collision_check()`). |
| `snake_ver_2.py` | ~131 | **v2:** Upgraded `snake(size)` to support **custom board sizes**. |
| `snake_ver_3.py` | ~106 | **v3:** Streamlined code splitting out `food_check()` for cleaner game loop readability (**recommended version**). |

## 🚀 How to Play
```bash
python snake_ver_3.py
```

## 🔧 Ideas to Improve
- Add non-blocking real-time key input (`curses` or `keyboard` library) so the snake keeps gliding automatically.
- Track & display score and persistent high score.
