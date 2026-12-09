from src.bubble_sort import bubble_sort_function


def test_sorting():
    assert bubble_sort_function([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
    assert bubble_sort_function([3, 1, 2]) == [1, 2, 3]
    assert bubble_sort_function([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort_function([3, 2, 1]) == [1, 2, 3]

def test_empty_and_single():
    assert bubble_sort_function([]) == []
    assert bubble_sort_function([5]) == [5]


def test_duplicates_and_negative():
    assert bubble_sort_function([3, -2, 3, -1]) == [-2, -1, 3, 3]


def test_changes_original():
    numbers = [5, 3, 1]
    result = bubble_sort_function(numbers)
    assert numbers == [1, 3, 5]
    assert result is numbers
