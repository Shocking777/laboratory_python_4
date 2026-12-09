import pytest

from src.generators.random_generatir import random_gen


def test_random_generator():
    result = random_gen(100, 67)
    assert len(result) == 100
    assert all(type(n) is int and -100000 <= n <= 100000 for n in result)


def test_one_element():
    assert len(random_gen(1, 67)) == 1


def test_empty():
    assert random_gen(0, 67) == []


def test_negative_amount():
    with pytest.raises(ValueError):
        random_gen(-1, 67)


def test_invalid_string():
    with pytest.raises(TypeError):
        random_gen("10", seed=67)


def test_invalid_float():
    with pytest.raises(TypeError):
        random_gen(2.5, seed=67)


def test_invalid_bool():
    with pytest.raises(TypeError):
        random_gen(True, seed=67)


def test_seed():
    assert random_gen(100, 67) == random_gen(100, 67)
