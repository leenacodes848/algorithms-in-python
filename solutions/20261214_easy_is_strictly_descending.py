from typing import List
def isStrictlyDescendingAfterShift(nums: List[int], t: int) -> bool:
    # # solution 1
    # # point the idx at -t
    # # 1 => -1 => len(nums) - 1
    # # 2 => -1 => len(nums) - 2

    # idxStart = (len(nums) - t) % len(nums)
    # idxCurr = (len(nums) - t + 1) % len(nums)
    # while idxCurr != idxStart:
    #     if nums[idxCurr] >= nums[idxCurr-1]:
    #         return False
    #     idxCurr = (idxCurr + 1) % len(nums)
    # return True

    # # solution 2
    # arrShifted = nums[len(nums) - t:] + nums[:len(nums)-t]
    # for idx in range(len(arrShifted)-1):
    #     if arrShifted[idx] <= arrShifted[idx+1]:
    #         return False
    # return True

    # # solution 3
    # arrLen = len(nums)
    # idxStart = (arrLen - t) % arrLen
    # for idx in range(arrLen - 1):
    #     curr = nums[(idxStart + idx) % arrLen]
    #     nxt = nums[(idxStart + idx + 1) % arrLen]
    #     if curr <= nxt:
    #         return False
    # return True

    # # solution 4

    # def valAt(idx):
    #     return nums[(idx - t) % len(nums)]

    # for idx in range(len(nums)-1):
    #     if valAt(idx) <= valAt(idx + 1):
    #         return False
    # return True

    # solution 5
    def numAt(idx):
        return nums[(idx-t) % len(nums)]

    for idx in range(len(nums) - 1):
        if numAt(idx) <= numAt(idx + 1):
            return False

    return True


def test_isStrictlyDescendingAfterShift():
    # Example from the problem
    assert isStrictlyDescendingAfterShift([3, 2, 1], 0) == True

    # Smallest inputs
    assert isStrictlyDescendingAfterShift([1], 0) == True          # one element always counts
    assert isStrictlyDescendingAfterShift([2, 1], 0) == True
    assert isStrictlyDescendingAfterShift([2, 1], 1) == False      # becomes [1, 2]
    assert isStrictlyDescendingAfterShift([1, 2], 1) == True       # becomes [2, 1]
    assert isStrictlyDescendingAfterShift([1, 2], 0) == False

    # Shifting an already-descending array breaks it
    assert isStrictlyDescendingAfterShift([3, 2, 1], 1) == False   # becomes [1, 3, 2]
    assert isStrictlyDescendingAfterShift([3, 2, 1], 2) == False   # becomes [2, 1, 3]

    # Only one shift amount works
    assert isStrictlyDescendingAfterShift([3, 2, 1, 5, 4], 2) == True    # becomes [5, 4, 3, 2, 1]
    assert isStrictlyDescendingAfterShift([3, 2, 1, 5, 4], 1) == False   # becomes [4, 3, 2, 1, 5]
    assert isStrictlyDescendingAfterShift([3, 2, 1, 5, 4], 3) == False   # becomes [1, 5, 4, 3, 2]

    # Shift direction matters (right, not left)
    assert isStrictlyDescendingAfterShift([1, 5, 4, 3, 2], 4) == True    # becomes [5, 4, 3, 2, 1]
    assert isStrictlyDescendingAfterShift([1, 5, 4, 3, 2], 1) == False   # becomes [2, 1, 5, 4, 3]

    # Equal values are not strictly descending
    assert isStrictlyDescendingAfterShift([2, 2, 1], 0) == False
    assert isStrictlyDescendingAfterShift([3, 3], 1) == False
    assert isStrictlyDescendingAfterShift([1, 3, 3], 1) == False   # becomes [3, 1, 3]

    # Negative and extreme values
    assert isStrictlyDescendingAfterShift([-1, -2, -3], 0) == True
    assert isStrictlyDescendingAfterShift([-3, -1, -2], 2) == True        # becomes [-1, -2, -3]
    assert isStrictlyDescendingAfterShift([-10**9, 10**9], 1) == True     # becomes [10**9, -10**9]
    assert isStrictlyDescendingAfterShift([10**9, -10**9], 1) == False

    # Max length (200,000)
    n = 200000
    desc = list(range(n, 0, -1))                    # n, n-1, ..., 1
    assert isStrictlyDescendingAfterShift(desc, 0) == True

    k = 123456
    rotated = desc[k:] + desc[:k]                   # the right shift by k puts it back in order
    assert isStrictlyDescendingAfterShift(rotated, k) == True
    assert isStrictlyDescendingAfterShift(rotated, k - 1) == False   # off by one
    assert isStrictlyDescendingAfterShift(rotated, k + 1) == False   # off by one

    with_dup = desc[:]
    with_dup[100000] = with_dup[100001]             # one equal pair in the middle
    assert isStrictlyDescendingAfterShift(with_dup, 0) == False

    print("all tests passed")
