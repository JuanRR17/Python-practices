from task import Task, Priority
from typing import TypedDict, Unpack, NotRequired

class TaskData(TypedDict):
    task_id: int
    title: str
    description: str
    priority: Priority
    completed: NotRequired[bool]

class TaskManager:
    def __init__(self) -> None:
        self._tasks:list[Task] = []

    def add_task(self, task:Task)-> None:
        self._tasks.append(task)

    def add_tasks(self, *tasks:Task) -> None:
        for task in tasks:
            self.add_task(task)

    def get_tasks(self) -> list[Task]:
        return self.tasks

    def create_task(self,**task_data:Unpack[TaskData]) -> Task:
        new_task = Task(**task_data)
        self.add_task(new_task)
        return new_task

    @property
    def tasks(self) -> list[Task]:
        return self._tasks.copy()