class Person:
    #create the constructor  for creating a new Person object
    def __init__(self, name:str):
        self.name = name

        # create the getter for accessing the properties of the person object
        @property
        def name(self) -> str:
            return self._name
        
        # create the setter method

        @name.setter
        def name(self, value:str) -> None:
             # This setter controls what values can be assigned to name
             # It prevents empty names or names with only spaces

             if not value or not value.strip():
                 raise ValueError("Name cannot be empty.")
             # Store the cleaned value in a protected attribute
             self._name = value.strip()
        
        def __str__(self) -> str:
            # This controls what is shown when we print the object
            return self.name

