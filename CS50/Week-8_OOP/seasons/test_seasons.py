import pytest
from datetime import date
from seasons import BirthDate

# Because date.today() will return a different date depending on the day:
# Class created to substitute the call to date.today()
class FrozenDate(date):
    @classmethod
    def today(cls):
        return cls(2026, 12, 21)

# We substitute "seasons.date" by FrozenDate so we we make date.today()
# we will be actually calling .today() inside FrozenDate
@pytest.fixture(autouse=True)
def freeze_today(monkeypatch):
    monkeypatch.setattr("seasons.date", FrozenDate)

def test_birthdate_valid():
    # Arrange
    person = BirthDate(date(1985,3,17))

    # Act and Assert
    assert person.minutes_since_birth() == 21965760

def test_birthdate_future():
    # Arrange
    person = BirthDate(date(2085,3,17))

    with pytest.raises(ValueError, match = "Birth date cannot be in the future"):
        person.minutes_since_birth()

@pytest.mark.parametrize("birthdate, expected",[
    (date(1985,3,17),"Twenty-one million, nine hundred sixty-five thousand, seven hundred sixty minutes")
])
def test_birthdate_conv_to_words(birthdate,expected):
    # Arrange
    person = BirthDate(birthdate)

    # Act and Assert
    assert person.minutes_in_words() == expected

def test_birthdate_diff_dates():
    # Arrange
    person1 = BirthDate(date(1985,3,17))
    person2 = BirthDate(date(1985,4,24))

    # Act and Assert
    assert person1.minutes_in_words() != person2.minutes_in_words()
