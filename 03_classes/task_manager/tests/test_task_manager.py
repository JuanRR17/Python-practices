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

def test_get_tasks_returns_copy() -> None:
    # Arrange 
    task = Task(1, "Learn Python", "Practice OOP", "high")
    manager = TaskManager()
    manager.add_task(task)
    # Act
    tasks = manager.get_tasks()
    tasks.clear()
    # Assert
    assert len(manager.get_tasks()) == 1

def test_get_tasks_contains_same_objects() -> None:
    task = Task(1, "Learn Python", "Practice OOP", "high")
    manager = TaskManager()
    manager.add_task(task)

    tasks = manager.get_tasks()

    assert tasks[0] is task

def test_add_tasks() -> None:
    # Arrange
    task1 = Task(1,"Aprender Python", "Practicar clases", "high")
    task2 = Task(2, "Aprender Java", "Practicar OOP", "medium")
    task3 = Task(3,"Aprender C++", "Practicar", "low")
    manager = TaskManager()

    # Act
    manager.add_tasks(task1,task2,task3)
    tasks = manager.get_tasks()

    # Assert
    assert len(tasks) == 3
    assert tasks[0] is task1
    assert tasks[1] is task2
    assert tasks[2] is task3

def test_add_tasks_unpacking() -> None:
    task1 = Task(1, "Aprender Python", "Practicar clases", "high")
    task2 = Task(2, "Aprender Java", "Practicar OOP", "medium")
    task3 = Task(3, "Aprender C++", "Practicar", "low")

    manager = TaskManager()
    tasks = [task1, task2, task3]

    manager.add_tasks(*tasks)

    result = manager.get_tasks()

    assert len(result) == 3
    assert result == tasks
    assert all(a is b for a, b in zip(result, tasks))

def test_create_task_from_dictionary() -> None:
    task_data = {
    "task_id": 4,
    "title": "Aprender Python",
    "description": "Practicar kwargs",
    "priority": "high"
}
    task = Task(**task_data)

    assert task.task_id == task_data["task_id"]
    assert task.title == task_data["title"]
    assert task.description == task_data["description"]
    assert task.priority == task_data["priority"]
    assert task.completed is False
