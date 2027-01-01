# 🗄 `PROJECTS/DBMS_PYTHON/` — Interactive MySQL CLI Manager

> **Navigation:** [← Repository Root](../../README.md) • [← `PROJECTS/`](../README.md)

A menu-driven Python command-line wrapper around **MySQL** that lets beginners browse, inspect, create, and display databases and tables interactively without memorizing raw SQL syntax every time.

---

## 📁 Files

| File | Size | Purpose |
| :--- | :---: | :--- |
| `dbms-python-project.py` | ~16 KB | Main interactive DBMS CLI script (`showdatabases`, `showtables`, `usedata`, `desc`, `display`, etc.). |
| `dbms-python-project_(out_put).txt` | ~30 KB | Reference copy / sample output capture showing full interactive session flow. |

---

## 🚀 How to Run

```bash
pip install mysql-connector-python
python dbms-python-project.py
```

*(Make sure a local MySQL server is running and enter your MySQL host/user/password when prompted.)*

## 🔧 Ideas to Improve
- Swap hardcoded credentials (if any) for `.env` / `getpass.getpass()`.
- Add parameterized queries (`%s`) everywhere to prevent SQL injection when practicing real-world DBMS apps.
- Export query results to `.csv` or `pandas` tables.
