import pytest

def is_even(n):
    return n % 2 == 0

@pytest.mark.parametrize("n, expected", [
    (12, True),
    (13, False),
    (0, True),
    (-14, True),
    (-13, False)
])

@pytest.mark.api
def test_is_even(n, expected):
    assert is_even(n) == expected