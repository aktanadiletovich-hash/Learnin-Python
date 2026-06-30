from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from task import Task
from matrix import EisenhowerMatrix


console = Console()


class UI:

    @staticmethod
    def ask_bool(text):

        while True:

            answer = input(text).lower()

            if answer == "yes":
                return True

            if answer == "no":
                return False

            print("Type Yes or No.")

    @staticmethod
    def create_task():

        title = input("Title: ")
        description = input("Description: ")

        important = UI.ask_bool("Important (Yes/No): ")
        urgent = UI.ask_bool("Urgent (Yes/No): ")

        return Task(title, description, important, urgent)

    @staticmethod
    def show_tasks(tasks):

        if len(tasks) == 0:
            console.print("[red]No tasks.[/red]")
            return

        table = Table(title="To-Do List")

        table.add_column("ID")
        table.add_column("Title")
        table.add_column("Description")
        table.add_column("Category")
        table.add_column("Completed")

        for i in range(len(tasks)):

            task = tasks[i]

            if task.completed:
                color = "green"
                status = "Yes"
            else:
                color = "yellow"
                status = "No"

            table.add_row(
                str(i + 1),
                task.title,
                task.description,
                EisenhowerMatrix.category(task),
                f"[{color}]{status}[/{color}]"
            )

        console.print(table)

    @staticmethod
    def show_matrix(tasks):

        groups = {
            "Important + Urgent": [],
            "Important + Not Urgent": [],
            "Not Important + Urgent": [],
            "Not Important + Not Urgent": []
        }

        for task in tasks:
            groups[EisenhowerMatrix.category(task)].append(task.title)

        colors = {
            "Important + Urgent": "red",
            "Important + Not Urgent": "green",
            "Not Important + Urgent": "yellow",
            "Not Important + Not Urgent": "cyan"
        }

        for category in groups:

            if groups[category]:
                text = "\n".join(groups[category])
            else:
                text = "Empty"

            console.print(
                Panel(
                    text,
                    title=category,
                    border_style=colors[category]
                )
            )