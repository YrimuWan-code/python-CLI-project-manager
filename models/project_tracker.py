class Task:
    """Represents a single task within a project."""

    def __init__(self, title, contributor, status="pending"):
        self._title = title
        self._contributor = contributor
        self._status = status

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value or not value.strip():
            raise ValueError("Task title cannot be empty.")
        self._title = value.strip()

    @property
    def contributor(self):
        return self._contributor

    @contributor.setter
    def contributor(self, value):
        self._contributor = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        allowed = {"pending", "in-progress", "complete"}
        if value not in allowed:
            raise ValueError(f"Status must be one of: {allowed}")
        self._status = value

    def complete(self):
        """Mark this task as complete."""
        self._status = "complete"

    def to_dict(self):
        """Serialize task to a dictionary for JSON storage."""
        return {
            "title": self._title,
            "contributor": self._contributor,
            "status": self._status,
        }

    def __str__(self):
        return f"[{self._status.upper()}] {self._title} (assigned to: {self._contributor})"

    def __repr__(self):
        return f"Task(title={self._title!r}, contributor={self._contributor!r}, status={self._status!r})"
