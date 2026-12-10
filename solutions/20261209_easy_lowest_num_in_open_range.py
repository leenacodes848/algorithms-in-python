from typing import List

def findLowestInRange(numbers: List[int], nRange: List[int]) -> int:
    res = 0
    for n in numbers:
        if n > nRange[0] and n < nRange[1]:
            if res == 0 or n < res:
                res = n
    return res


# Example 1
# numbers = [11,4,23,9,10]
# nRange = [5,12]
# return = 9
# The values strictly between 5 and 12 are 11, 9, and 10. Their minimum is 9.

# Example 2
# numbers = [1,3,2]
# nRange = [1,1]
# return = 0
# No integer can be strictly greater than 1 and strictly less than 1 at the same time, so the result is 0.

# Example 3
# numbers = [7,23,3,1,3,5,2]
# nRange = [2,7]
# return = 3
# The qualifying values are 3, 3, and 5. The smallest is 3.
def test_findLowestInRange():
    assert findLowestInRange([11,4,23,9,10], [5,12]) == 9
    assert findLowestInRange([1,3,2], [1,1]) == 0
    assert findLowestInRange([7,23,3,1,3,5,2], [2,7]) == 3
    assert findLowestInRange([], [0, 10]) == 0
    assert findLowestInRange([5], [0, 10]) == 5
    print("All tests passed.")