class Task:
    """A simple project task."""
    def __init__(self, title: str, status: str = "pending", assigned_to: str = ""):
        self.title = title
        self.status = status
        self.assigned_to = assigned_to

    def to_dict(self):
        return {
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to,
        }
