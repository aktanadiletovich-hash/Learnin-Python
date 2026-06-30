class EisenhowerMatrix:

    @staticmethod
    def category(task):

        if task.important and task.urgent:
            return "Important + Urgent"

        elif task.important and not task.urgent:
            return "Important + Not Urgent"

        elif not task.important and task.urgent:
            return "Not Important + Urgent"

        else:
            return "Not Important + Not Urgent"