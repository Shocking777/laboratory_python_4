from .validation_recursion import validation_recursion


def fast_exp_alg_iter(number: int, exponent: int) -> int:
    """
    Выполняет быстрое возведение в степень итеративным способом
    :param number: Основание степени
    :param exponent: Показатель степени
    :return: Результат возведения числа в степень
    """
    validation_recursion(number, exponent)
    if exponent == 0:
        return 1

    result = 1

    while exponent > 0:
        if exponent % 2 == 0:
            exponent //= 2
            number = number * number

        elif exponent % 2 == 1:
            exponent -= 1
            result = result * number

    return result