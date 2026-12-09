from .validation_generators import valid_gen


def inv_sor_gen(amount: int) -> list:
    """
    Создает инвертировано отсортированный массив.
    :param amount: Количество чисел в массиве
    :return: Инвертировано отсортированный массив
    """
    valid_gen(amount)
    return list(range(amount - 1, -1, -1))


if __name__ == "__main__":
    print(inv_sor_gen(15))