from task_manager import TaskManager
from task import Task

def test_add_task() -> None:
    # Arrange
    task = Task(1, "Learn Python", "Practice OOP", "high")
    task_manager = TaskManager()
    # Act
    task_manager.add_task(task)
    # Assert
    assert len(task_manager.tasks) == 1
    assert task_manager.tasks[0] is task