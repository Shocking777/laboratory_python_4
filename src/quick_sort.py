def quick_sort(numbers: list[int]) -> list[int]:
    """
    Сортирует массив методом "разделяй и властвуй".
    :param numbers: Исходный массив с числами
    :return: Отсортированный массив
    """
    left = []
    right = []
    center = []
    if len(numbers) < 2:
        return numbers



    pivot = numbers[len(numbers) // 2]

    for i in numbers:
        if i > pivot:
            right.append(i)
        elif i < pivot:
            left.append(i)
        elif i == pivot:
            center.append(i)

    Right = quick_sort(right)

    Left = quick_sort(left)

    return Left+center+Right

if __name__ == "__main__":
    print(quick_sort([1,5,3,6,8,9,0,2]))






