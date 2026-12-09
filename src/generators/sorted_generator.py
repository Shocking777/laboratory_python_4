from .validation_generators import valid_gen


def sorted_gen(amount: int) -> list:
    """
    Создает отсортированный массив.
    :param amount: Количество чисел в массиве
    :return: Отсортированный массив
    """
    valid_gen(amount)
    return list(range(amount))


if __name__ == "__main__":
    print(sorted_gen(15))