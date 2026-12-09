import random

from .validation_generators import valid_gen


def random_gen(amount: int,seed: int) -> list:
    """
    Создает массив с рандомными числами
    :param amount: Количество чисел в массиве
    :param seed: Сид генератора
    :return: Массив с рандомными числами
    """
    valid_gen(amount)
    result = []
    rng = random.Random(seed)
    for n in range(amount):
        result.append(rng.randint(-100000,100000))
    return result

if __name__ == "__main__":
    print(random_gen(42,10))


