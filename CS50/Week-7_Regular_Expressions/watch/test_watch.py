import pytest
from watch import parse

@pytest.mark.parametrize("s",[
    '<iframe src="http://www.youtube.com/embed/xvFZjo5PgG0"></iframe>',
    '<iframe width="560" height="315" src="http://www.youtube.com/embed/xvFZjo5PgG0" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>'
])
def test_parse_valid(s):
    assert parse(s) == "https://youtu.be/xvFZjo5PgG0"