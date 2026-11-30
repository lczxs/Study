from calc import add, divide


def test_add():
    assert add(1, 2) == 3


def test_divide_normal():
    assert divide(6, 3) == 2


def test_divide_by_zero_raises():
    import pytest

    with pytest.raises(ValueError, match="除数不能为 0"):
        divide(1, 0)
