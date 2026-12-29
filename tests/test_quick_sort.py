from algorithm_zoo.sorting.quick_sort import quick_sort


def test_quick_sort_unbalanced_partitions() -> None:
    # The middle element is the minimum after each successive partition.
    values = list(range(1999, 0, -2)) + list(range(0, 2000, 2))
    assert quick_sort(values) == list(range(2000))


def test_quick_sort_preserves_duplicates_and_input() -> None:
    values = [3, -1, 2, 2, 0]
    assert quick_sort(values) == [-1, 0, 2, 2, 3]
    assert values == [3, -1, 2, 2, 0]
