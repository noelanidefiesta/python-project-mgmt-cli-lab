class Project:
    """A simple project owned by a user (email)."""
    def __init__(self, title: str, owner_email: str, description: str = "", due_date: str = ""):
        self.title = title
        self.owner_email = owner_email
        self.description = description
        self.due_date = due_date

    def to_dict(self):
        return {
            "title": self.title,
            "owner_email": self.owner_email,
            "description": self.description,
            "due_date": self.due_date,
        }
