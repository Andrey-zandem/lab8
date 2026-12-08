import pytest
from task3 import add


def test_add():
    assert add(5, 6) == 11
    assert add(-3, 2) == -1
    assert add(0, 1378) == 1378


def test_add_with_strings():
    assert add("5", "6") == 11


def test_add_with_invalid_values():
    with pytest.raises(ValueError):
        add("Привет", 5)
