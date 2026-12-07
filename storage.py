
import json
import os

# Location of the data folder
DATA_FOLDER = "data"
DATA_FILE = os.path.join(DATA_FOLDER, "tasks.json")


def load_tasks():
    """Load saved subjects from the JSON file."""

    os.makedirs(DATA_FOLDER, exist_ok=True)

    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            tasks = json.load(file)

        if isinstance(tasks, list):
            return tasks

        return []

    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks):
    """Save subjects into the JSON file."""

    os.makedirs(DATA_FOLDER, exist_ok=True)

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)
