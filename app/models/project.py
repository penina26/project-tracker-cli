from app.models.task import Task  # Import Task so a project can contain task objects


class Project:
    _id_counter = 1  # Class variable used to auto-generate project IDs

    def __init__(self, name: str, owner_id: int, project_id: int = None, tasks=None):
        # Set the project name using the setter below
        self.name = name

        # Store the ID of the user who owns this project
        self.owner_id = owner_id

        # If tasks are provided, use them; otherwise start with an empty list
        self.tasks = tasks if tasks is not None else []

        # If a project ID is provided, use it
        # This is useful when loading projects from JSON
        if project_id is not None:
            self.id = project_id

            # Make sure the class counter stays ahead of existing IDs
            if project_id >= Project._id_counter:
                Project._id_counter = project_id + 1
        else:
            # Otherwise generate a new project ID automatically
            self.id = Project._id_counter
            Project._id_counter += 1

    @property
    def name(self) -> str:
        # Getter for project name
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        # Validate the project name before saving it
        if not value or not value.strip():
            raise ValueError("Project name cannot be empty.")

        self._name = value.strip()

    def add_task(self, task: Task) -> None:
        # Add a Task object to this project's task list
        self.tasks.append(task)

    def get_task(self, task_id: int):
        # Find and return a task by its ID
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None  # Return None if no matching task is found

    def to_dict(self) -> dict:
        # Convert the Project object into a dictionary for JSON storage
        return {
            "id": self.id,
            "name": self.name,
            "owner_id": self.owner_id,
            "tasks": [task.to_dict() for task in self.tasks]  # Convert each task to a dict
        }

    @classmethod
    def from_dict(cls, data: dict):
        # Rebuild Task objects from the saved list of task dictionaries
        tasks = [Task.from_dict(task_data) for task_data in data.get("tasks", [])]

        # Return a new Project object using the saved values
        return cls(
            name=data["name"],
            owner_id=data["owner_id"],
            project_id=data["id"],
            tasks=tasks
        )

    def __repr__(self) -> str:
        # Define how the project appears when printed
        return f"Project(id={self.id}, name='{self.name}', owner_id={self.owner_id}, tasks={len(self.tasks)})"