import pytest

def test_one_plus_one():
    assert 1 + 1 == 2

def test_one_plus_two():
    a = 1
    b = 2
    c = 3
    assert a + b == c


def test_divided_by_zero():
    with pytest.raises(ZeroDivisionError) as e:
        num = 1/0
    assert 'division by zero' in str(e.value)

# mutltiplication test ideas:
# two positive integers
# identify: multiply by 1
# zero: multiply by 0
# positive by negative
# negative by negative
# floats

product_cases = [
    (2, 3, 6), # two positive integers
    (5, 1, 5), # identify: multiply by 1
    (4, 0, 0), # zero: multiply by 0
    (3, -2, -6), # positive by negative
    (-4, -5, 20), # negative by negative
    (2.5, 4.0, 10.0) # floats
]
@pytest.mark.parametrize('a, b, product_cases', product_cases)
def test_multiplication(a, b, product_cases):
    assert a * b == product_cases