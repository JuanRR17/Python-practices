import pytest
from um import count

@pytest.mark.parametrize("s,expected", [
    ("hello, um, world",1),
    ("hello, um, world, um, ok",2),
    ("um, hello, um, world",2),
    ("um...",1),
    ("um",1),
    ("um?",1),
    ("yum",0),
    ("Um, thanks for the album.",1),
    ("Um, thanks, um...",2)
])
def test_count_valid(s,expected):
    assert count(s) == expected

