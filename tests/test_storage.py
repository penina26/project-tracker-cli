from app.models.user import User
from app.models.project import Project
from app.storage import save_data, load_data


def test_save_and_load_data():
    # Create sample users and projects
    users = [User("Alice", "alice@example.com")]
    projects = [Project("App", owner_id=users[0].id)]

    # Save them to the JSON database
    save_data(users, projects)

    # Load them back from the JSON database
    loaded_users, loaded_projects = load_data()

    # Check that at least one user and one project were loaded
    assert len(loaded_users) >= 1
    assert len(loaded_projects) >= 1