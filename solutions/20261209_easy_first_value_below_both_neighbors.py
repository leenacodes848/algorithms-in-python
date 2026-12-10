from typing import List
def firstValleyValue(nums: List[int]) -> int:
    res = -1
    for idx in range(1, len(nums)-1):

        if nums[idx -1] > nums[idx] and nums[idx+1] > nums[idx]:
            return nums[idx]
    return res

def test_firstValleyValue():
    # The 3 examples from the problem
    assert firstValleyValue([8, 3, 5, 2, 4]) == 3      # first valley wins, not the smallest
    assert firstValleyValue([1, 2, 3]) == -1           # increasing, no valley
    assert firstValleyValue([5, 1, 1, 5]) == -1        # equal neighbors fail the strict check

    # Smallest input (length 3)
    assert firstValleyValue([3, 1, 3]) == 1
    assert firstValleyValue([5, 5, 5]) == -1           # all equal
    assert firstValleyValue([3, 2, 1]) == -1           # decreasing

    # The first and last elements never count
    assert firstValleyValue([0, 5, 6]) == -1           # smallest value is at the start
    assert firstValleyValue([6, 5, 0]) == -1           # smallest value is at the end
    assert firstValleyValue([1, 2, 3, 2, 1]) == -1     # a peak, not a valley

    # The answer can be 0, which isn't the same as -1
    assert firstValleyValue([1, 0, 1]) == 0

    # Where the valley is
    assert firstValleyValue([2, 1, 2, 0, 2]) == 1      # two valleys, return the first
    assert firstValleyValue([1, 5, 2, 8]) == 2         # valley isn't at index 1
    assert firstValleyValue([5, 4, 3, 2, 1, 9]) == 1   # valley is at the last interior index

    # A flat stretch isn't a valley, but a real valley after it still counts
    assert firstValleyValue([5, 1, 1, 5, 0, 5]) == 0
    assert firstValleyValue([4, 2, 2, 1, 3]) == 1

    # Largest values (up to 10^9)
    assert firstValleyValue([10**9, 0, 10**9]) == 0
    assert firstValleyValue([10**9, 10**9 - 1, 10**9]) == 10**9 - 1

    # Max length (10^5)
    assert firstValleyValue(list(range(99999, 0, -1)) + [10**9]) == 1   # valley at the very end
    assert firstValleyValue([7] * 100000) == -1                         # no valley anywhere

    print("all tests passed")


