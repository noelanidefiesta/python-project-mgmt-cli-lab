# Project Management CLI (Beginner Version)

This is THE very simple command‑line tool to manage **Users**, **Projects**, and **Tasks** with JSON file storage.

## Quick Start

```bash
# 1) Create and activate a virtual environment (recommended)
python3 -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run the CLI
python main.py --help
```

### Example Commands

```bash
# Add a user
python main.py add-user --name "Alex" --email "alex@example.com"

# List users
python main.py list-users

# Add a project for a user
python main.py add-project --user "alex@example.com" --title "CLI Tool" --description "Build the CLI" --due-date "2025-12-31"

# List projects for a user
python main.py list-projects --user "alex@example.com"

# Add a task to a project
python main.py add-task --project "CLI Tool" --title "Implement add-task" --assigned-to "alex@example.com"

# List tasks for a project
python main.py list-tasks --project "CLI Tool"

# Mark a task complete
python main.py complete-task --project "CLI Tool" --title "Implement add-task"
```

## Run Tests

```bash
pytest -q
```

## Folders

- `main.py`: CLI entry point using `argparse`.
- `models/`: simple classes for `User`, `Project`, `Task`.
- `storage/json_store.py`: loads/saves a single `db.json` file.
- `data/db.json`: gets created automatically when you first save.
- `tests/`: tiny tests for models and CLI behavior.

This project follows the lab instructions (to the best of my knowledge and abilities ofc): classes and relationships, argparse CLI, JSON persistence,
one external package, and basic tests.
