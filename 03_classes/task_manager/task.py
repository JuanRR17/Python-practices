from typing import Literal
# defining a personal type
Priority = Literal["low", "medium", "high"]
VALID_PRIORITIES = ("low", "medium", "high")

class Task:
    def __init__(
            self,
            task_id:int,
            title:str,
            description:str,
            priority:Priority,
            completed:bool = False
            ) -> None:

        if priority not in VALID_PRIORITIES:
            raise ValueError("Invalid priority")
        self.task_id:int = task_id
        self.title:str = title
        self.description:str = description
        self._priority:Priority = priority
        self._completed:bool = completed

    def __str__(self) -> str:
        # [1] Learn Python | Priority: high | Status: Pending
        status = "Completed" if self._completed else "Pending"
        return f"[{self.task_id}] {self.title} | Priority: {self._priority} | Status: {status}"

    def complete(self) -> None:
        self._completed = True

    def reopen(self) -> None:
        self._completed = False

    @property
    def completed(self) -> bool:
        return self._completed

    @property
    def priority(self) -> Priority:
        return self._priority

