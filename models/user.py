from models.person import Person
from models.project import Project


class User(Person):
    """Represents a user in the project tracker. Inherits from Person."""

    # Class-level counter for unique IDs
    _id_counter = 1

    def __init__(self, name, email="", projects=None):
        super().__init__(name, email)
        self.id = User._id_counter
        User._id_counter += 1
        # Convert raw dicts to Project objects if needed
        self.projects = [
            Project(**p) if isinstance(p, dict) else p
            for p in (projects or [])
        ]

    def add_project(self, project):
        """Add a Project object to this user."""
        if not isinstance(project, Project):
            raise TypeError("Expected a Project instance.")
        self.projects.append(project)

    def get_project(self, name):
        """Find a project by name (case-insensitive)."""
        for project in self.projects:
            if project.name.lower() == name.lower():
                return project
        return None

    def to_dict(self):
        """Serialize user to a dictionary for JSON storage."""
        return {
            "name": self._name,
            "email": self._email,
            "projects": [p.to_dict() for p in self.projects],
        }

    def __str__(self):
        return f"User: {self._name} | Email: {self._email or 'N/A'} | Projects: {len(self.projects)}"

    def __repr__(self):
        return f"User(name={self._name!r}, email={self._email!r}, projects={len(self.projects)})"
