from rich.console import Console
from rich.table import Table

# Create one shared console object for pretty terminal output
console = Console()


def print_users(users):
    # Create a table for displaying users
    table = Table(title="Users")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Email", style="magenta")

    # Add one row per user
    for user in users:
        table.add_row(str(user.id), user.name, user.email)

    # Print the table  in the terminal
    console.print(table)


def print_projects(projects):
    # Create a table for displaying projects
    table = Table(title="Projects")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Owner ID", style="yellow")
    table.add_column("Tasks", style="magenta")

    # Add one row per project
    for project in projects:
        table.add_row(
            str(project.id),
            project.name,
            str(project.owner_id),
            str(len(project.tasks))
        )

    console.print(table)


def print_tasks(project):
    # Create a table showing tasks for one project
    table = Table(title=f"Tasks for Project: {project.name}")
    table.add_column("Task ID", style="cyan")
    table.add_column("Title", style="green")
    table.add_column("Completed", style="yellow")
    table.add_column("Contributors", style="magenta")

    for task in project.tasks:
        contributors = ", ".join(task.contributors) if task.contributors else "-"
        table.add_row(
            str(task.id),
            task.title,
            str(task.completed),
            contributors
        )

    console.print(table)