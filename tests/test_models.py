from app.models.user import User
from app.models.task import Task
from app.models.project import Project


def test_create_user():
    # Create a user object
    user = User("Penina", "penina@example.com")

    # Check that the values were stored correctly
    assert user.name == "Penina"
    assert user.email == "penina@example.com"


def test_task_completion():
    # Create a task
    task = Task("Write documentation")

    # A new task should start as incomplete
    assert task.completed is False

    # Mark the task as complete
    task.mark_complete()

    # Now it should be True
    assert task.completed is True


def test_project_add_task():
    # Create a project
    project = Project("Tracker App", owner_id=1)

    # Create a task
    task = Task("Build CLI")

    # Add the task to the project
    project.add_task(task)

    # Check that the project now contains one task
    assert len(project.tasks) == 1

    # Check that the added task has the expected title
    assert project.tasks[0].title == "Build CLI"