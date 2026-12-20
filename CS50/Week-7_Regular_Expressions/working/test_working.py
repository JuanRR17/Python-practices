import pytest
from working import convert

@pytest.mark.parametrize(
        "s , expected",
        [
            ("9:00 AM to 5:00 PM","09:00 to 17:00"),
            ("9 AM to 5 PM","09:00 to 17:00"),
            ("9:00 AM to 5 PM","09:00 to 17:00"),
            ("9 AM to 5:00 PM","09:00 to 17:00"),
            ("10 AM to 8:50 PM","10:00 to 20:50"),
            ("10:30 PM to 8 AM","22:30 to 08:00"),
            ("12:00 AM to 12:00 PM","00:00 to 12:00"),
            ("12 AM to 12 PM","00:00 to 12:00")
        ]
)
def test_convert_valid(s,expected):
    assert convert(s) == expected

@pytest.mark.parametrize("s",[
    "9:60 AM to 5:60 PM",
    "9 AM - 5 PM",
    "09:00 AM - 17:00 PM",
    "09 AM to 5:001 PM",
    "9AM to 5PM"
])
def test_convert_invalid(s):
    # Act and Assert
    with pytest.raises(ValueError):
        convert(s)