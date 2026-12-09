import random

from .validation_generators import valid_gen


def random_gen_dupl(amount: int,seed: int) -> list:
    """
    Создает отсортированный массив с большим количеством дубликатов.
    :param amount: Количество чисел в массиве.
    :param seed: Сид генератора
    :return: Отсортированный массив с большим количеством дубликатов
    """
    valid_gen(amount)
    result = []
    dbg = random.Random(seed)
    for n in range(amount):
        result.append(dbg.randint(0,5))
    return result

if __name__ == "__main__":
    print(random_gen_dupl(10,42))