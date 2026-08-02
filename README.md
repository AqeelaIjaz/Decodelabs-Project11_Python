# DecodeLabs — Project 1: The To-Do List (Python)

A simple command-line To-Do List where users can add tasks and view them —
built on the most fundamental Python data structure: the **list**.

## What it does
- Add a task → stored in a Python list (`my_tasks.append(task)`)
- View all tasks → looped and numbered using `enumerate()`
- Basic validation → empty tasks are rejected
- Styled terminal output (colors + ASCII banner) for a clean demo/video

## Requirements
- Python 3.8 or newer
- Two small packages: `colorama` (terminal colors) and `pyfiglet` (ASCII banner)

## How to run

1. Open this folder in a terminal (or in VS Code).
2. Install the two packages:
   ```
   pip install -r requirements.txt
   ```
3. Run the program:
   ```
   python todo.py
   ```
4. Use the menu:
   - `1` → add a task
   - `2` → view all tasks
   - `3` → exit (also prints your final task list)

## Why this matters (from the brief)
This isn't about complex algorithms — it's about **data management**.
Storing multiple items in a single variable (a list) is the exact same idea
that grows into full databases later in the course. `my_tasks = []` today,
a SQL table tomorrow.

## Key concepts used
| Concept | Where |
|---|---|
| Empty list | `my_tasks = []` |
| Append | `my_tasks.append(task)` |
| Loop + index | `for index, task in enumerate(my_tasks, start=1)` |
| Basic validation | Rejects empty/blank input before adding |
| Entry point guard | `if __name__ == "__main__":` |

## Notes on recording a demo for LinkedIn
- Run it in a terminal with a dark theme + a nice font (e.g. VS Code's
  integrated terminal, or Windows Terminal) — the colors will look sharp.
- Add 2–3 tasks live, then choose option `2` to show them listed and numbered.
- Keep the clip short (15–20 seconds) — show add → view → exit.
