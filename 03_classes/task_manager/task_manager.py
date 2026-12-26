from task import Task

class TaskManager:
    def __init__(self) -> None:
        self._tasks:list[Task] = []

    def add_task(self, task:Task)-> None:
        self._tasks.append(task)

    def get_tasks(self) -> list[Task]:
        return self.tasks

    @property
    def tasks(self) -> list[Task]:
        return self._tasks.copy()