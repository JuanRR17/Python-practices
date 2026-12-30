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

    def get_completed_tasks(self) -> list[Task]:
        return list(filter(lambda task:task.completed,self.get_tasks()))

    def get_pending_tasks(self) -> list[Task]:
        return list(filter(lambda task: not task.completed,self.get_tasks()))

    def get_task_titles(self) -> list[str]:
        return list(map(lambda task: task.title,self.get_tasks()))

    def get_pending_task_titles(self) -> list[str]:
        return list(
            map(lambda task: task.title,
                filter(lambda task: not task.completed,self.tasks)
            )
        )

    def get_tasks_by_priority(self, *priorities:Priority) -> list[Task]:
        return list(filter(lambda task: task.priority in priorities ,self.tasks))

    @property
    def tasks(self) -> list[Task]:
        return self._tasks.copy()