import pytest
from numb3rs import validate

@pytest.mark.parametrize("ip", ["0.0.0.0", "255.255.255.255", "123.123.123.123"])
def test_validate_valid(ip):
    # Arrange
    # Act and Assert
    assert validate(ip) == "True"