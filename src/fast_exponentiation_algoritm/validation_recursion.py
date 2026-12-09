def validation_recursion(number: int,exponent: int) -> None:
    """
    Проверяет входные данные (для функций быстрого возведения в степень) на корректность.
    :param number: Основание степени
    :param exponent: Показатель степени числа
    """

    if type(exponent) is not int:
        raise TypeError("Степень должна быть числом")


    if type(number) is not int:
        raise TypeError("Number должен быть числом")


    if exponent < 0:
        raise ValueError("Степень должна быть положительная")

