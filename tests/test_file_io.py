import pytest
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models.user import User
from models.project import Project
from models.project_tracker import Task
from utils.file_io import load_data, save_data


@pytest.fixture
def tmp_db(tmp_path):
    """Return a path to a temporary db.json file."""
    return str(tmp_path / "db.json")


def test_save_and_load_round_trip(tmp_db):
    user = User(name="Alex", email="alex@test.com")
    project = Project(name="Tracker", description="desc", due_date="2025-12-31")
    task = Task(title="Build CLI", contributor="Alex", status="pending")
    project.add_task(task)
    user.add_project(project)

    db = {"Alex": user}
    save_data(db, path=tmp_db)

    loaded = load_data(path=tmp_db)
    assert "Alex" in loaded
    assert loaded["Alex"].name == "Alex"
    assert loaded["Alex"].email == "alex@test.com"
    assert len(loaded["Alex"].projects) == 1
    assert loaded["Alex"].projects[0].name == "Tracker"
    assert len(loaded["Alex"].projects[0].tasks) == 1
    assert loaded["Alex"].projects[0].tasks[0].title == "Build CLI"


def test_load_missing_file(tmp_path):
    result = load_data(path=str(tmp_path / "nonexistent.json"))
    assert result == {}


def test_load_malformed_json(tmp_db):
    with open(tmp_db, 'w') as f:
        f.write("this is not json{{{{")
    result = load_data(path=tmp_db)
    assert result == {}


def test_save_creates_file(tmp_db):
    db = {"Sam": User(name="Sam")}
    save_data(db, path=tmp_db)
    assert os.path.exists(tmp_db)


def test_load_empty_db(tmp_db):
    with open(tmp_db, 'w') as f:
        json.dump({"users": []}, f)
    result = load_data(path=tmp_db)
    assert result == {}
