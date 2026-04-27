import pytest

class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (5, 7, 12),
    (-1, -1, -2),
    (4, 5, 9)
])
def test_add(a, b, expected):
    result = Calculator().add(a, b)
    assert result == expected

@pytest.mark.parametrize("a, b, expected", [
    (5, 2, 3),
    (10, 7, 3),
    (-1, -1, 0),
    (4, 5, -1)
])
def test_subtract(a, b, expected):
    result = Calculator().subtract(a, b)
    assert result == expected

@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 6),
    (5, 7, 35),
    (-1, -1, 1),
    (4, 5, 20)
])
def test_multiply(a, b, expected):
    result = Calculator().multiply(a, b)
    assert result == expected

@pytest.mark.parametrize("a, b, expected", [
    (6, 3, 2),
    (10, 5, 2),
    (-4, -2, 2),
    (20, 4, 5)
])
def test_divide_by_zero(a, b, expected):
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        Calculator().divide(a, b)
