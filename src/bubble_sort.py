def bubble_sort_function(numbers: list[int]) -> list[int]:
    """
    Cортирует массив методом пузырьковой сортировки.
    :param numbers: Исходный массив с числами
    :return: Отсортированный массив
    """
    i = 0
    j = 1
    end = len(numbers)
    while end > 0:
        while j < end:
            if numbers[i] > numbers[j]:
                numbers[i], numbers[j] = numbers[j], numbers[i]
                j += 1
                i += 1
            elif  numbers[i] < numbers[j]:
                 j += 1
                 i += 1
            elif numbers[i] == numbers[j]:
                i += 1
                j += 1
        end -= 1
        i = 0
        j = 1
    return numbers

if __name__ == "__main__":
    print(bubble_sort_function([-3,8,5,1,3,4,6,6,8,0,9]))