# Study & Task Planner CLI

A Python command-line application for managing study and personal tasks with persistent JSON storage (`tasks.json`).

## Features
- Add new study or task items with subject/topic, task title, optional due date (`YYYY-MM-DD`), and priority (`High`, `Medium`, `Low`)
- View all tasks or filter specifically to pending tasks
- Mark tasks as completed by Task ID
- Automatically saves and loads tasks from `tasks.json`

## Project Structure
```text
StudyTaskPlanner/
├── main.py
├── tasks.json
└── README.md