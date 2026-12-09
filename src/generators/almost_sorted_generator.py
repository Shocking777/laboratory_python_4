import random

from src.constants import PERCENTAGE_OF_UNSORTED_VARIABLES

from .sorted_generator import sorted_gen
from .validation_generators import valid_gen


def alm_sor_gen(amount: int,seed: int) -> list:
    """
    Создает почти отсортированный массив.
    :param amount: Количество чисел в массиве
    :param seed: Сид генератора
    :return: Почти отсортированный массив
    """
    valid_gen(amount)
    result = sorted_gen(amount)
    if amount < 2:
        return result
    swap_count = max(1, int(amount * PERCENTAGE_OF_UNSORTED_VARIABLES))
    rng = random.Random(seed)
    for _ in range(swap_count):
        i,j = rng.sample(range(amount), 2)
        result[i],result[j] = result[j],result[i]
    return result


if __name__ == "__main__":
    print(alm_sor_gen(12,21))


