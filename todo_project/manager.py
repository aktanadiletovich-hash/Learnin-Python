from storage import Storage


class TaskManager:

    def __init__(self):
        self.tasks = Storage.load_tasks()

    def save(self):
        Storage.save_tasks(self.tasks)

    def add_task(self, task):
        self.tasks.append(task)
        self.save()

    def delete_task(self, index):
        del self.tasks[index]
        self.save()

    def edit_task(self, index, task):
        self.tasks[index] = task
        self.save()

    def complete_task(self, index):
        self.tasks[index].completed = True
        self.save()

    def get_tasks(self):
        return self.tasks