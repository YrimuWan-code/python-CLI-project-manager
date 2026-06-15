import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models.project_tracker import Task
from models.project import Project
from models.user import User


# ── Task Tests ────────────────────────────────────────────────────────────────

class TestTask:
    def test_task_creation(self):
        task = Task(title="Write tests", contributor="Alex", status="pending")
        assert task.title == "Write tests"
        assert task.contributor == "Alex"
        assert task.status == "pending"

    def test_task_default_status(self):
        task = Task(title="Deploy", contributor="Sam")
        assert task.status == "pending"

    def test_task_complete(self):
        task = Task(title="Review PR", contributor="Alex")
        task.complete()
        assert task.status == "complete"

    def test_task_invalid_status(self):
        task = Task(title="Test", contributor="Alex")
        with pytest.raises(ValueError):
            task.status = "done"

    def test_task_to_dict(self):
        task = Task(title="Fix bug", contributor="Alex", status="in-progress")
        d = task.to_dict()
        assert d == {"title": "Fix bug", "contributor": "Alex", "status": "in-progress"}

    def test_task_str(self):
        task = Task(title="Deploy", contributor="Sam", status="complete")
        assert "COMPLETE" in str(task)
        assert "Deploy" in str(task)


# ── Project Tests ─────────────────────────────────────────────────────────────

class TestProject:
    def test_project_creation(self):
        project = Project(name="CLI Tool", description="A tracker", due_date="2025-12-31")
        assert project.name == "CLI Tool"
        assert project.description == "A tracker"
        assert project.due_date == "2025-12-31"

    def test_project_add_task(self):
        project = Project(name="API")
        task = Task(title="Design endpoints", contributor="Alex")
        project.add_task(task)
        assert len(project.tasks) == 1

    def test_project_add_task_type_error(self):
        project = Project(name="API")
        with pytest.raises(TypeError):
            project.add_task("not a task")

    def test_project_get_task(self):
        project = Project(name="API")
        task = Task(title="Write docs", contributor="Sam")
        project.add_task(task)
        found = project.get_task("Write docs")
        assert found is task

    def test_project_get_task_case_insensitive(self):
        project = Project(name="API")
        task = Task(title="Write Docs", contributor="Sam")
        project.add_task(task)
        assert project.get_task("write docs") is task

    def test_project_get_task_not_found(self):
        project = Project(name="API")
        assert project.get_task("Nonexistent") is None

    def test_project_to_dict(self):
        project = Project(name="CLI", description="desc", due_date="2025-01-01")
        d = project.to_dict()
        assert d["name"] == "CLI"
        assert d["tasks"] == []

    def test_project_tasks_from_dicts(self):
        """Tasks passed as dicts should be converted to Task objects."""
        raw = [{"title": "T1", "contributor": "Alex", "status": "pending"}]
        project = Project(name="X", tasks=raw)
        assert isinstance(project.tasks[0], Task)


# ── User Tests ────────────────────────────────────────────────────────────────

class TestUser:
    def test_user_creation(self):
        user = User(name="Alex", email="alex@example.com")
        assert user.name == "Alex"
        assert user.email == "alex@example.com"

    def test_user_add_project(self):
        user = User(name="Alex")
        project = Project(name="Tracker")
        user.add_project(project)
        assert len(user.projects) == 1

    def test_user_add_project_type_error(self):
        user = User(name="Alex")
        with pytest.raises(TypeError):
            user.add_project("not a project")

    def test_user_get_project(self):
        user = User(name="Alex")
        project = Project(name="Tracker")
        user.add_project(project)
        assert user.get_project("Tracker") is project

    def test_user_get_project_case_insensitive(self):
        user = User(name="Alex")
        project = Project(name="Tracker")
        user.add_project(project)
        assert user.get_project("tracker") is project

    def test_user_get_project_not_found(self):
        user = User(name="Alex")
        assert user.get_project("Ghost") is None

    def test_user_to_dict(self):
        user = User(name="Alex", email="alex@example.com")
        d = user.to_dict()
        assert d["name"] == "Alex"
        assert d["email"] == "alex@example.com"
        assert d["projects"] == []

    def test_user_inherits_person(self):
        from models.person import Person
        user = User(name="Alex")
        assert isinstance(user, Person)

    def test_user_projects_from_dicts(self):
        """Projects passed as dicts should be converted to Project objects."""
        raw = [{"name": "P1", "description": "", "due_date": "", "tasks": []}]
        user = User(name="Alex", projects=raw)
        assert isinstance(user.projects[0], Project)
