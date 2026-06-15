from models.project_tracker import Task
class Project:
    """Represents a project belonging to a user, containing multiple tasks."""

    def __init__(self, name, description="", due_date="", tasks=None):
        self._name = name
        self._description = description
        self._due_date = due_date
        # Convert raw dicts to Task objects if needed
        self.tasks = [
            Task(**t) if isinstance(t, dict) else t
            for t in (tasks or [])
        ]

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value or not value.strip():
            raise ValueError("Project name cannot be empty.")
        self._name = value.strip()

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        self._description = value

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        self._due_date = value

    def add_task(self, task):
        """Add a Task object to this project."""
        if not isinstance(task, Task):
            raise TypeError("Expected a Task instance.")
        self.tasks.append(task)

    def get_task(self, title):
        """Find a task by title (case-insensitive)."""
        for task in self.tasks:
            if task.title.lower() == title.lower():
                return task
        return None

    def to_dict(self):
        """Serialize project to a dictionary for JSON storage."""
        return {
            "name": self._name,
            "description": self._description,
            "due_date": self._due_date,
            "tasks": [t.to_dict() for t in self.tasks],
        }

    def __str__(self):
        task_count = len(self.tasks)
        done = sum(1 for t in self.tasks if t.status == "complete")
        return f"Project: {self._name} | Tasks: {done}/{task_count} complete | Due: {self._due_date or 'N/A'}"

    def __repr__(self):
        return f"Project(name={self._name!r}, tasks={len(self.tasks)})"
