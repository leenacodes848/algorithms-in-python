# https://leetcode.com/problems/subarray-sum-equals-k/
# Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.

# A subarray is a contiguous non-empty sequence of elements within an array.
# Example 1:

# Input: nums = [1,1,1], k = 2
# Output: 2
# Example 2:

# Input: nums = [1,2,3], k = 3
# Output: 2

# Constraints:
# 1 <= nums.length <= 2 * 104
# -1000 <= nums[i] <= 1000
# -107 <= k <= 107

from typing import List

def subarraySum(nums: List[int], k: int) -> int:
    # solution 1
    # use a hashmap to keep track of the prefix sums
    intRes = 0
    intTotal = 0

    dictPrefixSums: dict[int, int] = {0: 1}

    for num in nums:
        intTotal += num
        diff = intTotal - k
        intRes += dictPrefixSums.get(diff, 0)
        dictPrefixSums[intTotal] = 1 + dictPrefixSums.get(intTotal, 0)
    return intRes



def test_subarraySum():
    assert subarraySum([1,1,1], 2) == 2
    assert subarraySum([1,2,3], 3) == 2
    assert subarraySum([1,2,3], 4) == 0
    assert subarraySum([1,2,3], 5) == 1
    print("All tests passed.")