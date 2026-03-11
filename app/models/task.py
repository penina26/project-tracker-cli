class Task:
    _id_counter = 1 # Class variable used to auto-generate task IDs
    #create  the construct of the class task
    def __init__(self, title: str, contributors=None, completed: bool = False, task_id: int = None):
        # Set the task title using the setter below
        self.title = title

        # If contributors are not provided, use an empty list
        # Contributors represent people working on the task
        self.contributors = contributors if contributors is not None else []
        # Track whether the task is completed or not
        self.completed = completed

        # If a task ID is provided, use it
        # This helps when loading tasks back from JSON
        if task_id is not None:
            self.id = task_id

            # Keep the class counter ahead of existing IDs
            if task_id >= Task._id_counter:
                Task._id_counter = task_id + 1
        else:
            # Otherwise generate a new ID automatically
            self.id = Task._id_counter
            Task._id_counter += 1
    #encapsulation-- use getter to get the task title and setter  to set and validate it

    @property
    def title(self) -> str:
        # Getter for title
        return self._title
    @title.setter
    def title(self, value: str) -> None:
        # Prevent empty task titles
        if not value or not value.strip():
            raise ValueError("Task title cannot be empty.")

        # Store cleaned title
        self._title = value.strip()

    # Mark the task as completed
    def mark_complete(self) -> None:        
        self.completed = True

    # Convert the Task object into a dictionary for JSON storage
    def to_dict(self) -> dict:        
        return {
            "id": self.id,
            "title": self.title,
            "contributors": self.contributors,
            "completed": self.completed
        }
    
    # Recreate a Task object from dictionary data
    @classmethod
    def from_dict(cls, data: dict):        
        return cls(
            title=data["title"],
            contributors=data.get("contributors", []),
            completed=data.get("completed", False),
            task_id=data["id"]
        )
    
    # define how the task will look when  printed
    def __repr__(self) -> str:        
        status = "Done" if self.completed else "Pending"
        return f"Task(id={self.id}, title='{self.title}', status='{status}')"


