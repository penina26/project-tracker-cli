import argparse

from app.models.user import User
from app.models.project import Project
from app.models.task import Task
from app.storage import load_data, save_data, find_user, find_project
from app.utils import print_users, print_projects, print_tasks, console


def add_user(args):
    # Load existing users and projects from JSON
    users, projects = load_data()

    # Create a new User object using command-line arguments
    user = User(args.name, args.email)

    # Add the user to the list
    users.append(user)

    # Save updated data back to JSON
    save_data(users, projects)

    console.print(f"[green]User created:[/green] {user}")


def list_users(args):
    # Load current data
    users, _ = load_data()

    # If no users exist, show a message
    if not users:
        console.print("[yellow]No users found.[/yellow]")
        return

    # Display users in a table
    print_users(users)


def add_project(args):
    # Load current data
    users, projects = load_data()

    # Find the user who should own the project
    user = find_user(users, args.user_id)

    if not user:
        console.print("[red]User not found.[/red]")
        return

    # Create the project and link it to that user by owner_id
    project = Project(args.name, owner_id=user.id)
    projects.append(project)

    # Optional: also add project object to the user instance in memory
    user.add_project(project)

    save_data(users, projects)
    console.print(f"[green]Project created:[/green] {project}")


def list_projects(args):
    # Load data
    _, projects = load_data()

    # If user provided a specific user_id, filter projects
    if args.user_id:
        filtered_projects = [project for project in projects if project.owner_id == args.user_id]

        if not filtered_projects:
            console.print("[yellow]No projects found for this user.[/yellow]")
            return

        print_projects(filtered_projects)
        return

    # Otherwise show all projects
    if not projects:
        console.print("[yellow]No projects found.[/yellow]")
        return

    print_projects(projects)


def add_task(args):
    # Load current data
    users, projects = load_data()

    # Find the project where the task should be added
    project = find_project(projects, args.project_id)

    if not project:
        console.print("[red]Project not found.[/red]")
        return

    # Parse contributors if provided
    contributors = []
    if args.contributors:
        contributors = [name.strip() for name in args.contributors.split(",") if name.strip()]

    # Create the Task object
    task = Task(args.title, contributors=contributors)

    # Add task to the project
    project.add_task(task)

    # Save updated data
    save_data(users, projects)

    console.print(f"[green]Task added:[/green] {task}")


def list_tasks(args):
    # Load data
    _, projects = load_data()

    # Find the project
    project = find_project(projects, args.project_id)

    if not project:
        console.print("[red]Project not found.[/red]")
        return

    if not project.tasks:
        console.print("[yellow]No tasks found in this project.[/yellow]")
        return

    # Display tasks in a table
    print_tasks(project)


def complete_task(args):
    # Load data
    users, projects = load_data()

    # Find the project
    project = find_project(projects, args.project_id)

    if not project:
        console.print("[red]Project not found.[/red]")
        return

    # Find the task inside the project
    task = project.get_task(args.task_id)

    if not task:
        console.print("[red]Task not found.[/red]")
        return

    # Mark the task as complete
    task.mark_complete()

    # Save updated data
    save_data(users, projects)

    console.print(f"[green]Task marked complete:[/green] {task}")


def build_parser():
    # Create the top-level argument parser with instructions
    parser = argparse.ArgumentParser(
    description="""
                Project Management CLI Tool

                Workflow:
                1) Create a user:
                    python main.py add-user "Jane Doe" jane@example.com

                2) List users:
                    python main.py list-users

                3) Create a project:
                    python main.py add-project 1 "Network Upgrade"

                4) Add a task:
                    python main.py add-task 1 "Configure RADIUS" --contributors "Alice,Bob"

                5) Complete a task:
                    python main.py complete-task 1 1
                """,
                    formatter_class=argparse.RawTextHelpFormatter
    )

    # Create a container for subcommands like add-user, add-project, etc.
    subparsers = parser.add_subparsers(dest="command")

    # ADD USER
    add_user_parser = subparsers.add_parser("add-user", help="Add a new user")
    add_user_parser.add_argument("name", help="Name of the user")
    add_user_parser.add_argument("email", help="Email of the user")
    add_user_parser.set_defaults(func=add_user)

    # LIST USERS 
    list_users_parser = subparsers.add_parser("list-users", help="List all users")
    list_users_parser.set_defaults(func=list_users)

    # ADD PROJECT 
    add_project_parser = subparsers.add_parser("add-project", help="Add a project for a user")
    add_project_parser.add_argument("user_id", type=int, help="ID of the user who owns the project")
    add_project_parser.add_argument("name", help="Project name")
    add_project_parser.set_defaults(func=add_project)

    # LIST PROJECTS
    list_projects_parser = subparsers.add_parser("list-projects", help="List projects")
    list_projects_parser.add_argument("--user-id", type=int, required=False, help="Filter projects by user ID")
    list_projects_parser.set_defaults(func=list_projects)

    # ADD TASK 
    add_task_parser = subparsers.add_parser("add-task", help="Add a task to a project")
    add_task_parser.add_argument("project_id", type=int, help="Project ID")
    add_task_parser.add_argument("title", help="Task title")
    add_task_parser.add_argument("--contributors", required=False, help="Comma-separated contributor names")
    add_task_parser.set_defaults(func=add_task)

    # LIST TASKS 
    list_tasks_parser = subparsers.add_parser("list-tasks", help="List tasks in a project")
    list_tasks_parser.add_argument("project_id", type=int, help="Project ID")
    list_tasks_parser.set_defaults(func=list_tasks)

    # COMPLETE TASK 
    complete_task_parser = subparsers.add_parser("complete-task", help="Mark a task as complete")
    complete_task_parser.add_argument("project_id", type=int, help="Project ID")
    complete_task_parser.add_argument("task_id", type=int, help="Task ID")
    complete_task_parser.set_defaults(func=complete_task)

    return parser