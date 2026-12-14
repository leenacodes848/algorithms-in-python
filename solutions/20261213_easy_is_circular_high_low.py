
from typing import List
def isCircularHighLow(values: List[int]) -> bool:
    # # solution 1
    # # strictly higher than or strictly lower than both neighbors
    # if values[0] < values[1]:
    #     if values[0] >= values[-1]:
    #         return False
    # if values[0] > values[1]:
    #     if values[0] <= values[-1]:
    #         return False

    # for idx in range(1, len(values)-1):
    #     if values[idx] == values[idx -1] or values[idx] == values[idx+1]:
    #         return False
    #     if values[idx] > values[idx-1]:
    #         if values[idx] <= values[idx + 1]:
    #             return False
    #     if values[idx] < values[idx-1]:
    #         if values[idx] >= values[idx + 1]:
    #             return False
    # return True

    # solution 2
    arrLen = len(values)
    for idx in range(arrLen):
        left, mid, right = values[idx-1], values[idx], values[(idx+1)%arrLen]
        if not (left > mid < right or left < mid > right):
            return False
    return True


def test_isCircularHighLow():
    # The 2 examples from the problem
    assert isCircularHighLow([1, 3, 2, 4]) == True     # low, high, low, high
    assert isCircularHighLow([1, 2, 3, 4]) == False    # just increasing

    # Smallest length (4)
    assert isCircularHighLow([3, 1, 4, 2]) == True     # starts with a high
    assert isCircularHighLow([1, 2, 1, 2]) == True     # repeated values, but never next to each other
    assert isCircularHighLow([2, 1, 2, 1]) == True
    assert isCircularHighLow([1, 2, 4, 3]) == False    # 2 sits between 1 and 4

    # Equal neighbors are never allowed
    assert isCircularHighLow([2, 2, 2, 2]) == False    # all equal
    assert isCircularHighLow([1, 1, 2, 2]) == False    # equal pairs in the middle
    assert isCircularHighLow([1, 3, 2, 1]) == False    # last and first are equal (wraparound)

    # Wraparound: the inside is fine, but the first/last elements break it
    assert isCircularHighLow([4, 6, 1, 5, 2, 3]) == False   # 4 sits between 3 and 6

    # Longer arrays
    assert isCircularHighLow([1, 5, 2, 6, 3, 7, 4, 8]) == True
    assert isCircularHighLow([1, 5, 2, 6, 6, 7, 4, 8]) == False   # one equal pair in the middle

    # Negative and extreme values
    assert isCircularHighLow([-1, -3, -2, -4]) == True
    assert isCircularHighLow([-10**9, 10**9, -10**9, 10**9]) == True
    assert isCircularHighLow([10**9, -10**9, 10**9 - 1, -10**9 + 1]) == True

    # Max length (100,000)
    big = [i % 2 for i in range(100000)]               # 0, 1, 0, 1, ...
    assert isCircularHighLow(big) == True

    broken_end = big[:]
    broken_end[-1] = 0                                 # ..., 0, 0 then wraps to 0
    assert isCircularHighLow(broken_end) == False

    broken_mid = big[:]
    broken_mid[50000] = 5                              # one bad value in the middle
    assert isCircularHighLow(broken_mid) == False

    print("all tests passed")