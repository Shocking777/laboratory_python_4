import pytest

from src.generators.sorted_generator import sorted_gen


def test_sorted_generator():
    assert sorted_gen(5) == [0, 1, 2, 3, 4]
    assert sorted_gen(1) == [0]


def test_empty():
    assert sorted_gen(0) == []


def test_negative_amount():
    with pytest.raises(ValueError):
        sorted_gen(-1)


def test_invalid_string():
    with pytest.raises(TypeError):
        sorted_gen("10")


def test_invalid_float():
    with pytest.raises(TypeError):
        sorted_gen(2.5)


def test_invalid_bool():
    with pytest.raises(TypeError):
        sorted_gen(True)
