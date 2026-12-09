from src.quick_sort import quick_sort


def test_sorting():
    assert quick_sort([3, 1, 2]) == [1, 2, 3]
    assert quick_sort([1, 2, 3]) == [1, 2, 3]
    assert quick_sort([3, 2, 1]) == [1, 2, 3]


def test_empty_and_single():
    assert quick_sort([]) == []
    assert quick_sort([5]) == [5]


def test_duplicates_and_negative():
    assert quick_sort([3, -2, 3, -1]) == [-2, -1, 3, 3]
