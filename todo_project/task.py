class Task:
    def __init__(self, title, description="", important=False, urgent=False, completed=False):
        self.title = title
        self.description = description
        self.important = important
        self.urgent = urgent
        self.completed = completed

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "important": self.important,
            "urgent": self.urgent,
            "completed": self.completed
        }

    @staticmethod
    def from_dict(data):
        return Task(
            data["title"],
            data["description"],
            data["important"],
            data["urgent"],
            data["completed"]
        )