import json
import os

from models.user import User
from models.project import Project
from models.project_tracker import Task

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'db.json')


def load_data(path=DB_PATH):
    """
    Load users from a JSON file and return a dict keyed by username.
    Returns an empty dict if file is missing or malformed.
    """
    if not os.path.exists(path):
        return {}

    try:
        with open(path, 'r') as f:
            data = json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Warning: Could not read data file ({e}). Starting fresh.")
        return {}

    db = {}
    for user_data in data.get('users', []):
        projects = []
        for project_data in user_data.get('projects', []):
            tasks = []
            for task_data in project_data.get('tasks', []):
                task = Task(
                    title=task_data.get('title', ''),
                    contributor=task_data.get('contributor', ''),
                    status=task_data.get('status', 'pending'),
                )
                tasks.append(task)
            project = Project(
                name=project_data.get('name', ''),
                description=project_data.get('description', ''),
                due_date=project_data.get('due_date', ''),
                tasks=tasks,
            )
            projects.append(project)
        user = User(
            name=user_data.get('name', ''),
            email=user_data.get('email', ''),
            projects=projects,
        )
        db[user.name] = user

    return db


def save_data(db, path=DB_PATH):
    """
    Persist the db dict (keyed by username) to a JSON file.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    try:
        with open(path, 'w') as f:
            json.dump({"users": [u.to_dict() for u in db.values()]}, f, indent=2)
    except IOError as e:
        print(f"Error: Could not save data ({e}).")
