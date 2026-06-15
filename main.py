import argparse
import sys

from models.user import User
from models.project import Project
from models.project_tracker import Task
import utils.file_io import load_data, save_data

# ── Handlers ──────────────────────────────────────────────────────────────────

def handle_add_user(args, db):
    """Create a new user and save to db."""
    name = args.name.strip()
    if name in db:
        print(f"Error: User '{name}' already exists.")
        return
    db[name] = User(name=name, email=args.email or "")
    utils.file_io.save_data(db)
    print(f"User '{name}' added successfully.")


def handle_list_users(args, db):
    """List all users in the db."""
    if not db:
        print("No users found.")
        return
    print(f"\n{'─' * 40}")
    print(f"  {'NAME':<20} {'EMAIL':<20}")
    print(f"{'─' * 40}")
    for user in db.values():
        print(f"  {user.name:<20} {user.email or 'N/A':<20}")
    print(f"{'─' * 40}\n")


def handle_delete_user(args, db):
    """Delete a user from the db."""
    name = args.name.strip()
    if name not in db:
        print(f"Error: User '{name}' not found.")
        return
    del db[name]
    utils.file_io.save_data(db)
    print(f"User '{name}' deleted.")


def handle_add_project(args, db):
    """Add a project to an existing user."""
    user_name = args.user.strip()
    if user_name not in db:
        print(f"Error: User '{user_name}' not found.")
        return
    user = db[user_name]
    if user.get_project(args.title):
        print(f"Error: Project '{args.title}' already exists for user '{user_name}'.")
        return
    project = Project(
        name=args.title.strip(),
        description=args.description or "",
        due_date=args.due_date or "",
    )
    user.add_project(project)
    utils.file_io.save_data(db)
    print(f"Project '{args.title}' added to user '{user_name}'.")


def handle_list_projects(args, db):
    """List all projects for a given user."""
    user_name = args.user.strip()
    if user_name not in db:
        print(f"Error: User '{user_name}' not found.")
        return
    user = db[user_name]
    if not user.projects:
        print(f"No projects found for '{user_name}'.")
        return
    print(f"\nProjects for {user_name}:")
    print(f"{'─' * 50}")
    for project in user.projects:
        print(f"  {project}")
    print(f"{'─' * 50}\n")


def handle_add_task(args, db):
    """Add a task to a project."""
    user_name = args.user.strip()
    if user_name not in db:
        print(f"Error: User '{user_name}' not found.")
        return
    project = db[user_name].get_project(args.project)
    if not project:
        print(f"Error: Project '{args.project}' not found for user '{user_name}'.")
        return
    if project.get_task(args.title):
        print(f"Error: Task '{args.title}' already exists in project '{args.project}'.")
        return
    task = Task(
        title=args.title.strip(),
        contributor=args.contributor or user_name,
        status="pending",
    )
    project.add_task(task)
    utils.file_io.save_data(db)
    print(f"Task '{args.title}' added to project '{args.project}'.")


def handle_list_tasks(args, db):
    """List all tasks for a project."""
    user_name = args.user.strip()
    if user_name not in db:
        print(f"Error: User '{user_name}' not found.")
        return
    project = db[user_name].get_project(args.project)
    if not project:
        print(f"Error: Project '{args.project}' not found.")
        return
    if not project.tasks:
        print(f"No tasks found in project '{args.project}'.")
        return
    print(f"\nTasks in '{project.name}':")
    print(f"{'─' * 50}")
    for task in project.tasks:
        print(f"  {task}")
    print(f"{'─' * 50}\n")


def handle_complete_task(args, db):
    """Mark a task as complete."""
    user_name = args.user.strip()
    if user_name not in db:
        print(f"Error: User '{user_name}' not found.")
        return
    project = db[user_name].get_project(args.project)
    if not project:
        print(f"Error: Project '{args.project}' not found.")
        return
    task = project.get_task(args.title)
    if not task:
        print(f"Error: Task '{args.title}' not found in project '{args.project}'.")
        return
    task.complete()
    utils.file_io.save_data(db)
    print(f"Task '{args.title}' marked as complete.")


# ── CLI Setup ─────────────────────────────────────────────────────────────────

def build_parser():
    parser = argparse.ArgumentParser(
        description="Project Tracker CLI — manage users, projects, and tasks."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # add-user
    p_add_user = subparsers.add_parser("add-user", help="Add a new user")
    p_add_user.add_argument("--name", required=True, help="User's name")
    p_add_user.add_argument("--email", help="User's email (optional)")

    # list-users
    subparsers.add_parser("list-users", help="List all users")

    # delete-user
    p_del_user = subparsers.add_parser("delete-user", help="Delete a user")
    p_del_user.add_argument("--name", required=True, help="User's name")

    # add-project
    p_add_proj = subparsers.add_parser("add-project", help="Add a project to a user")
    p_add_proj.add_argument("--user", required=True, help="Owner's name")
    p_add_proj.add_argument("--title", required=True, help="Project title")
    p_add_proj.add_argument("--description", help="Project description (optional)")
    p_add_proj.add_argument("--due-date", dest="due_date", help="Due date e.g. 2025-12-31")

    # list-projects
    p_list_proj = subparsers.add_parser("list-projects", help="List projects for a user")
    p_list_proj.add_argument("--user", required=True, help="User's name")

    # add-task
    p_add_task = subparsers.add_parser("add-task", help="Add a task to a project")
    p_add_task.add_argument("--user", required=True, help="Project owner's name")
    p_add_task.add_argument("--project", required=True, help="Project title")
    p_add_task.add_argument("--title", required=True, help="Task title")
    p_add_task.add_argument("--contributor", help="Assigned contributor (optional)")

    # list-tasks
    p_list_tasks = subparsers.add_parser("list-tasks", help="List tasks in a project")
    p_list_tasks.add_argument("--user", required=True, help="Project owner's name")
    p_list_tasks.add_argument("--project", required=True, help="Project title")

    # complete-task
    p_complete = subparsers.add_parser("complete-task", help="Mark a task as complete")
    p_complete.add_argument("--user", required=True, help="Project owner's name")
    p_complete.add_argument("--project", required=True, help="Project title")
    p_complete.add_argument("--title", required=True, help="Task title")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    db = utils.file_io.load_data()

    command_map = {
        "add-user": handle_add_user,
        "list-users": handle_list_users,
        "delete-user": handle_delete_user,
        "add-project": handle_add_project,
        "list-projects": handle_list_projects,
        "add-task": handle_add_task,
        "list-tasks": handle_list_tasks,
        "complete-task": handle_complete_task,
    }

    handler = command_map.get(args.command)
    if handler:
        handler(args, db)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()

