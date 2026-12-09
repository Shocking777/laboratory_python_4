import pytest

from src.generators.generator_with_a_large_number_of_duplicates import random_gen_dupl


def test_duplicates_generator():
    result = random_gen_dupl(100, 67)
    assert len(result) == 100
    assert all(type(n) is int and 0 <= n <= 5 for n in result)
    assert len(set(result)) <= 6


def test_one_element():
    assert len(random_gen_dupl(1, 67)) == 1


def test_empty():
    assert random_gen_dupl(0, 67) == []


def test_negative_amount():
    with pytest.raises(ValueError):
        random_gen_dupl(-1, 67)


def test_invalid_string():
    with pytest.raises(TypeError):
        random_gen_dupl("10", seed=67)


def test_invalid_float():
    with pytest.raises(TypeError):
        random_gen_dupl(2.5, seed=67)


def test_invalid_bool():
    with pytest.raises(TypeError):
        random_gen_dupl(True, seed=67)


def test_seed():
    assert random_gen_dupl(100, 67) == random_gen_dupl(100, 67)
