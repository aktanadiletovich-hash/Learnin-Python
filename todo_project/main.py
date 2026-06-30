from manager import TaskManager
from ui import UI
from task import Task


manager = TaskManager()

while True:

    print("\n===== TO DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Edit Task")
    print("4. Delete Task")
    print("5. Complete Task")
    print("6. Eisenhower Matrix")
    print("7. Exit")

    choice = input("Choice: ")

    if choice == "1":

        task = UI.create_task()
        manager.add_task(task)

    elif choice == "2":

        UI.show_tasks(manager.get_tasks())

    elif choice == "3":

        UI.show_tasks(manager.get_tasks())

        index = int(input("Task number: ")) - 1

        new_task = UI.create_task()

        manager.edit_task(index, new_task)

    elif choice == "4":

        UI.show_tasks(manager.get_tasks())

        index = int(input("Task number: ")) - 1

        manager.delete_task(index)

    elif choice == "5":

        UI.show_tasks(manager.get_tasks())

        index = int(input("Task number: ")) - 1

        manager.complete_task(index)

    elif choice == "6":

        UI.show_matrix(manager.get_tasks())

    elif choice == "7":

        break

    else:

        print("Invalid choice.")