import pytest

from src.generators.almost_sorted_generator import alm_sor_gen


def test_almost_sorted_generator():
    result = alm_sor_gen(100, 67)
    original = list(range(100))
    assert sorted(result) == original
    assert result != original
    assert sum(a != b for a, b in zip(result, original)) <= 10


def test_one_element():
    assert alm_sor_gen(1, 67) == [0]



def test_empty():
    assert alm_sor_gen(0, 67) == []


def test_negative_amount():
    with pytest.raises(ValueError):
        alm_sor_gen(-1, 67)


@pytest.mark.parametrize("amount", ["10", 2.5, True])
def test_invalid_amount(amount):
    with pytest.raises(TypeError):
        alm_sor_gen(amount, 67)


def test_seed():
    assert alm_sor_gen(100, 67) == alm_sor_gen(100, 67)
