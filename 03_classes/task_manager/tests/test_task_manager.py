import pytest
from task_manager import TaskManager, TaskData
from task import Task, Priority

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
    task_data: TaskData = {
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

@pytest.mark.parametrize("task_data, expected", [
    ({
        "task_id": 4,
        "title": "Aprender Python",
        "description": "Practicar kwargs",
        "priority": "high"
    },
    False),
    ({
        "task_id": 4,
        "title": "Aprender Python",
        "description": "Practicar kwargs",
        "priority": "high",
        "completed": True
    }, True)
    ])
def test_create_task(task_data:TaskData, expected:bool) -> None:
    manager = TaskManager()
    new = manager.create_task(**task_data)
    new_tasks = manager.get_tasks()

    assert new.task_id == task_data["task_id"]
    assert new.title == task_data["title"]
    assert new.description == task_data["description"]
    assert new.priority == task_data["priority"]
    assert new.completed is expected

    assert new_tasks[0] is new

def test_get_completed_tasks() -> None:
    # Arrange
    task1 = Task(1, "Aprender Python", "Practicar clases", "high")
    task2 = Task(2, "Aprender Java", "Practicar OOP", "medium")
    task3 = Task(3, "Aprender C++", "Practicar", "low")
    # Act
    manager = TaskManager()
    manager.add_tasks(task1,task2,task3)
    completed_tasks = manager.get_completed_tasks()
    # Assert
    assert len(completed_tasks) == 0

    # Act 
    task2.complete()
    task3.complete()
    completed_tasks = manager.get_completed_tasks()
    # Assert
    assert len(completed_tasks) == 2
    assert completed_tasks[0] is task2
    assert completed_tasks[1] is task3
    assert task1 not in completed_tasks

def test_get_pending_tasks() -> None:
    # Arrange
    task1 = Task(1, "Aprender Python", "Practicar clases", "high")
    task2 = Task(2, "Aprender Java", "Practicar OOP", "medium",True)
    task3 = Task(3, "Aprender C++", "Practicar", "low")
    # Act
    manager = TaskManager()
    manager.add_tasks(task1,task2,task3)

    pending_tasks = manager.get_pending_tasks()

    # Assert
    assert len(pending_tasks) == 2
    assert pending_tasks[0] is task1
    assert pending_tasks[1] is task3

    # Act
    task1.complete()
    task3.complete()
    pending_tasks = manager.get_pending_tasks()
    assert not pending_tasks

def test_get_task_titles() -> None:
    # Arrange
    task1 = Task(1, "Aprender Python", "Practicar clases", "high")
    task2 = Task(2, "Aprender Java", "Practicar OOP", "medium",True)
    task3 = Task(3, "Aprender C++", "Practicar", "low")
    # Act
    manager = TaskManager()
    manager.add_tasks(task1,task2,task3)
    titles = manager.get_task_titles()
    # Assert
    assert titles[0] == task1.title
    assert titles[1] == task2.title
    assert titles[2] == task3.title
    assert titles == [
        "Aprender Python",
        "Aprender Java",
        "Aprender C++"
    ]
    assert isinstance(titles, list)

def test_get_pending_titles() -> None:
    # Arrange
    task1 = Task(1, "Aprender Python", "Practicar clases", "high")
    task2 = Task(2, "Aprender Java", "Practicar OOP", "medium",True)
    task3 = Task(3, "Aprender C++", "Practicar", "low")
    # Act
    manager = TaskManager()
    manager.add_tasks(task1,task2,task3)
    titles = manager.get_pending_task_titles()
    # Assert
    assert titles == [
        "Aprender Python",
        "Aprender C++"
    ]
    assert isinstance(titles, list)
@pytest.mark.parametrize("priorities, expected", [
    (("high",), 1),
    (("high", "medium"), 2),
    ((), 0)
])
def test_get_tasks_by_priority(priorities:tuple[Priority,...] ,expected:int) -> None:
    # Arrange
    task1 = Task(1, "Aprender Python", "Practicar clases", "high")
    task2 = Task(2, "Aprender Java", "Practicar OOP", "medium",True)
    task3 = Task(3, "Aprender C++", "Practicar", "low")
    # Act
    manager = TaskManager()
    manager.add_tasks(task1,task2,task3)
    tasks_by_priority = manager.get_tasks_by_priority(*priorities)
    # Assert
    assert len(tasks_by_priority) == expected