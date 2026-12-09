from .validation_recursion import validation_recursion


def fast_exp_algo_rec(number: int, exponent: int) -> int:
    """
    Проверяет корректность входных данных и передаёт их
    во вспомогательную функцию для вычисления степени.

    :param number: Основание степени
    :param exponent: Показатель степени
    :return: Результат возведения числа в степень
    """
    validation_recursion(number, exponent)
    return back_fast_exp_alg_rec(number, exponent)



def back_fast_exp_alg_rec(number: int, exponent: int) -> int:
    """
    Выполняет быстрое возведение в степень рекурсивным способом без повторной проверки аргументов.

    :param number: Основание степени
    :param exponent: Показатель степени
    :return: Результат возведения числа в степень
    """

    if exponent == 0:
        return 1

    elif exponent == 1:
        return number

    elif exponent % 2 == 0:
        power = back_fast_exp_alg_rec(number,exponent//2)
        number = power * power

    elif exponent % 2 == 1:
        number = back_fast_exp_alg_rec(number,exponent-1) * number

    return number
