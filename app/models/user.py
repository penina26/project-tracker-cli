from app.models.person import Person


# Create the User class that inherits from Person
class User(Person):
    _id_counter = 1  # Class variable used to generate user IDs

    def __init__(self, name: str, email: str, user_id: int = None):
        # Call the constructor of the parent class (Person)
        # This sets the name attribute using the logic in Person
        super().__init__(name)

        # Assign email using the setter below
        self.email = email

        # If a user ID is provided, use it
        # This is useful when loading existing users from JSON
        if user_id is not None:
            self.id = user_id

            # Make sure the counter continues from the highest existing ID
            if user_id >= User._id_counter:
                User._id_counter = user_id + 1
        else:
            # If no ID is provided, generate one automatically
            self.id = User._id_counter
            User._id_counter += 1

        # Each user can have multiple projects
        # So we store the user's projects in a list
        self.projects = []

    @property
    def email(self) -> str:
        # Getter for email
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        # Validate the email before saving it
        if not value or "@" not in value:
            raise ValueError("Invalid email address")

        self._email = value.strip()

    def add_project(self, project) -> None:
        # Add a project to this user's list of projects
        self.projects.append(project)

    def to_dict(self) -> dict:
        # Convert the User object into a dictionary
        # This is useful when saving to JSON
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }

    @classmethod
    def from_dict(cls, data: dict):
        # Recreate a User object from JSON data
        return cls(
            name=data["name"],
            email=data["email"],
            user_id=data["id"]
        )

    def __repr__(self) -> str:
        # Define how the object appears when printed
        return f"User(id={self.id}, name='{self.name}', email='{self.email}')"