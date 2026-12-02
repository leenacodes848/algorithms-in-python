def binary_search(array: list[int], target: int) -> int:
    """
    Searches for a target value in a sorted array of integers using the binary search algorithm.

    Args:
        array: A sorted list of integers.
        target: The integer value to search for.

    Returns:
        The index of the target in the array if found, otherwise -1.
    """
    left, right = 0, len(array) - 1

    while left <= right:
        mid = (left + right) // 2
        if array[mid] == target:
            return mid
        elif array[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1
