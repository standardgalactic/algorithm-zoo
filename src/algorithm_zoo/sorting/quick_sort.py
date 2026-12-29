"""Quick sort implementation for comparative experiments."""


def quick_sort(values: list[int]) -> list[int]:
    """Sort in O(n log n) average time, O(n²) worst case, with O(n) extra space."""
    if len(values) <= 1:
        return values

    result: list[int] = []
    pending: list[tuple[list[int], list[int]]] = []
    while True:
        # Defer the equal and larger values until the smaller ones are sorted.
        while len(values) > 1:
            pivot = values[len(values) // 2]
            left = [v for v in values if v < pivot]
            middle = [v for v in values if v == pivot]
            right = [v for v in values if v > pivot]
            pending.append((middle, right))
            values = left

        result.extend(values)
        if not pending:
            return result
        middle, values = pending.pop()
        result.extend(middle)
