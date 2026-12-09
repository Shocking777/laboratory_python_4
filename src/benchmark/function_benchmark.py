import time
from collections.abc import Callable


def benchmark(function: Callable[[list[int]], list[int]],numbers: list[int],repeats: int = 5) -> float:
    """
    Измеряет среднее время выполнения сортировки

    :param function: Функция сортировки массива
    :param numbers: Исходный массив целых чисел
    :param repeats: Количество повторов
    :return: Среднее время сортировки
    """
    times = []
    for _ in range(repeats):
        copy_function = numbers.copy()
        start = time.perf_counter()
        function(copy_function)
        end = time.perf_counter()
        elapsed = end - start
        times.append(elapsed)
    average_time = sum(times) / len(times)
    return average_time

