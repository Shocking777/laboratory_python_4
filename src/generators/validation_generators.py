def valid_gen(amount: int) -> None:
    """
    Проверяет входные данные (для функций с генераторами) на корректность.
    :param amount: Количество чисел в массиве
    """
    if type(amount) != int:
        raise TypeError("amount должен быть числом")

    if amount < 0:
        raise ValueError("amount должен быть неотрицательным")
