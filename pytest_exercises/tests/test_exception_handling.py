import pytest
def divide(a, b):
    return a / b

def  test_divide():
    assert divide(15, 3) == 5
    assert divide(10, 2) == 5
    assert divide(-20, 4) == -5

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
        
