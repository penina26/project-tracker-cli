import json
import os

from app.models.user import User
from app.models.project import Project


# Path to the database file
DB_PATH = "data/db.json"


def ensure_db_exists():
    """
    Ensure the data folder and JSON file exist.
    If not, create it with empty structure.
    """
    os.makedirs("data", exist_ok=True)

    if not os.path.exists(DB_PATH):
        with open(DB_PATH, "w", encoding="utf-8") as file:
            json.dump({"users": [], "projects": []}, file, indent=4)


def load_data():
    """
    Load users and projects from the JSON file
    and convert them into Python objects.
    """
    ensure_db_exists()

    try:
        with open(DB_PATH, "r", encoding="utf-8") as file:
            raw = json.load(file)

            # Convert dictionaries into User objects
            users = [User.from_dict(u) for u in raw.get("users", [])]

            # Convert dictionaries into Project objects
            projects = [Project.from_dict(p) for p in raw.get("projects", [])]

            return users, projects

    except (json.JSONDecodeError, FileNotFoundError):
        # If file is corrupted or missing, return empty data
        return [], []


def save_data(users, projects):
    """
    Save users and projects into JSON file.
    """
    ensure_db_exists()

    data = {
        "users": [user.to_dict() for user in users],
        "projects": [project.to_dict() for project in projects]
    }

    with open(DB_PATH, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def find_user(users, user_id: int):
    """
    Find a user by ID.
    """
    for user in users:
        if user.id == user_id:
            return user
    return None


def find_project(projects, project_id: int):
    """
    Find a project by ID.
    """
    for project in projects:
        if project.id == project_id:
            return project
    return None