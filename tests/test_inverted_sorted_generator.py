import pytest

from src.generators.inverted_sorted_generator import inv_sor_gen


def test_inverted_generator():
    assert inv_sor_gen(5) == [4, 3, 2, 1, 0]
    assert inv_sor_gen(1) == [0]


def test_empty():
    assert inv_sor_gen(0) == []


def test_negative_amount():
    with pytest.raises(ValueError):
        inv_sor_gen(-1)


def test_invalid_string():
    with pytest.raises(TypeError):
        inv_sor_gen("10")


def test_invalid_float():
    with pytest.raises(TypeError):
        inv_sor_gen(2.5)


def test_invalid_bool():
    with pytest.raises(TypeError):
        inv_sor_gen(True)
