import pytest
from task import Task, Priority
from typing import cast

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
        # "cast" is to tell mypy to treat "urgent" as if it were Priority type
        Task(2, "Learn Python", "Practice OOP", cast(Priority, "urgent"))

def test_completed_property_has_no_setter() -> None:
    task = Task(1, "Learn Python", "Practice OOP", "high")

    with pytest.raises(AttributeError):
        setattr(task, "completed", True)
        # instead of task.completed = True so mypy doesn't raise an error

def test_priority_property_has_no_setter() -> None:
    task = Task(1, "Learn Python", "Practice OOP", "high")

    with pytest.raises(AttributeError):
        setattr(task, "priority", "urgent")
        # instead of task.priority = "urgent" so mypy doesn't raise an error
        

def test__str__output() -> None:
    # Arrange
    task = Task(1, "Learn Python", "Practice OOP", "high")
    # Assert
    assert str(task) == "[1] Learn Python | Priority: high | Status: Pending"
    assert task.__str__() == "[1] Learn Python | Priority: high | Status: Pending"
    # Act
    task.complete()
    assert str(task) == "[1] Learn Python | Priority: high | Status: Completed"
