import json
import os
from task import Task


class Storage:

    FILE_NAME = "tasks.json"

    @classmethod
    def load_tasks(cls):

        if not os.path.exists(cls.FILE_NAME):
            return []

        with open(cls.FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

        tasks = []

        for item in data:
            tasks.append(Task.from_dict(item))

        return tasks

    @classmethod
    def save_tasks(cls, tasks):

        data = []

        for task in tasks:
            data.append(task.to_dict())

        with open(cls.FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)