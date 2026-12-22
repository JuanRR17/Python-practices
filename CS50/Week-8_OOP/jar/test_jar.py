import pytest
from jar import Jar

def test_init():
    # Arrange
    jar = Jar(21)

    # Act and Assert
    assert jar.size == 0
    assert jar.capacity == 21

@pytest.mark.parametrize("capacity",[
    "cat",
    True,
    -3,
    0
])
def test_init_invalid(capacity):
    # Act and Assert
    with pytest.raises(ValueError, match = "Not a non-negative int"):
        jar = Jar(capacity)

def test_str():
    # Arrange
    jar = Jar()

    # Act and Arrange
    assert jar.__str__() == ""

    jar.deposit(6)
    assert jar.__str__() == "🍪🍪🍪🍪🍪🍪"

    jar.withdraw(4)
    assert jar.__str__() == "🍪🍪"

def test_deposit():
    # Arrange
    jar = Jar()

    # Act
    jar.deposit(4)

    # Assert
    assert jar.size == 4

def test_deposit_invalid():
    # Arrange
    jar = Jar()

    # Act
    with pytest.raises(ValueError, match = "Only positive integer numbers"):
        jar.deposit(-3)

    with pytest.raises(ValueError, match = "Only positive integer numbers"):
        jar.deposit("cat")

    with pytest.raises(ValueError, match = "Not space for those cookies"):
        jar.deposit(24)

def test_withdraw():
    # Arrange
    jar = Jar()

    # Act
    jar.deposit(11)
    jar.withdraw(4)

    # Assert
    assert jar.size == 7

@pytest.mark.parametrize("n",[-3,"cat",True])
def test_withdraw_invalid(n):
    # Arrange
    jar = Jar()

    # Act and Assert
    with pytest.raises(ValueError, match = "Only positive integer numbers"):
        jar.withdraw(n)

def test_withdraw_invalid_too_much():
    # Arrange
    jar = Jar()

    # Act and Assert
    with pytest.raises(ValueError, match = "Not enough cookies"):
        jar.withdraw(14)
