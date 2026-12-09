import pytest

from src.fast_exponentiation_algoritm.fast_exponentiation_algoritm_iter import (
    fast_exp_alg_iter,
)


def test_power():
    assert fast_exp_alg_iter(2, 10) == 1024
    assert fast_exp_alg_iter(3, 5) == 243


def test_zero_exponent():
    assert fast_exp_alg_iter(5, 0) == 1
    assert fast_exp_alg_iter(0, 0) == 1


def test_one_exponent():
    assert fast_exp_alg_iter(7, 1) == 7


def test_zero_number():
    assert fast_exp_alg_iter(0, 5) == 0


def test_negative_number():
    assert fast_exp_alg_iter(-2, 4) == 16
    assert fast_exp_alg_iter(-2, 5) == -32


def test_large_exponent():
    assert fast_exp_alg_iter(2, 100) == 2 ** 100
    assert fast_exp_alg_iter(1, 10000) == 1


def test_negative_exponent():
    with pytest.raises(ValueError):
        fast_exp_alg_iter(2, -3)


def test_float_exponent():
    with pytest.raises(TypeError):
        fast_exp_alg_iter(2, 2.5)


def test_string_exponent():
    with pytest.raises(TypeError):
        fast_exp_alg_iter(2, "3")


def test_string_number():
    with pytest.raises(TypeError):
        fast_exp_alg_iter("2", 3)


def test_float_number():
    with pytest.raises(TypeError):
        fast_exp_alg_iter(2.5, 3)


def test_bool_number():
    with pytest.raises(TypeError):
        fast_exp_alg_iter(True, 3)


def test_bool_exponent():
    with pytest.raises(TypeError):
        fast_exp_alg_iter(2, True)
