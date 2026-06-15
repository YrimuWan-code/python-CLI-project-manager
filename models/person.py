class Person:
    """Base class representing a person with a name and email."""

    def __init__(self, name, email=""):
        self._name = name
        self._email = email

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = value

    def __str__(self):
        return f"{self._name} ({self._email})" if self._email else self._name

    def __repr__(self):
        return f"Person(name={self._name!r}, email={self._email!r})"
