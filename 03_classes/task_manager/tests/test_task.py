import pytest
from task import Task

def test_create_task() -> None:
    # Arrange
    task = Task(1, "Learn Python", "Practice OOP", "high")

    # Assert
    assert task.task_id == 1
    assert task.title == "Learn Python"
    assert task.description == "Practice OOP"
    assert task.priority == "high"
    assert task.completed is False

def test_create_completed_task() -> None:
    # Arrange
    task = Task(2, "Learn Python", "Practice OOP", "high", True)

    # Assert
    assert task.completed is True

def test_complete() -> None:
    # Arrange
    task = Task(1, "Learn Python", "Practice OOP", "high")
    # Act
    task.complete()
    # Assert
    assert task.completed is True

def test_reopen() -> None:
    # Arrange
    task = Task(2, "Learn Python", "Practice OOP", "high", True)
    # Act
    task.reopen()
    # Assert
    assert task.completed is False

def test_invalid_priority() -> None:
    # Arrange
    # Assert
    with pytest.raises(ValueError, match = "Invalid priority"):
        Task(2, "Learn Python", "Practice OOP", "urgent")

def test_completed_property_has_no_setter() -> None:
    task = Task(1, "Learn Python", "Practice OOP", "high")

    with pytest.raises(AttributeError):
        task.completed = True

def test_priority_property_has_no_setter() -> None:
    task = Task(1, "Learn Python", "Practice OOP", "high")

    with pytest.raises(AttributeError):
        task.priority = "urgent"

def test__str__output() -> None:
    # Arrange
    task = Task(1, "Learn Python", "Practice OOP", "high")
    # Assert
    assert str(task) == "[1] Learn Python | Priority: high | Status: Pending"
    assert task.__str__() == "[1] Learn Python | Priority: high | Status: Pending"
    # Act
    task.complete()
    assert str(task) == "[1] Learn Python | Priority: high | Status: Completed"
