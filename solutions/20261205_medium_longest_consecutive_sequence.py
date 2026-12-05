# https://leetcode.com/problems/longest-consecutive-sequence/description/
# Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.

# You must write an algorithm that runs in O(n) time.
# Example 1:
# Input: nums = [100,4,200,1,3,2]
# Output: 4
# Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.
# Example 2:
# Input: nums = [0,3,7,2,5,8,4,6,0,1]
# Output: 9
# Example 3:
# Input: nums = [1,0,1,2]
# Output: 3
# Constraints:

# 0 <= nums.length <= 105
# -109 <= nums[i] <= 109

def longestConsecutive(nums: list[int]) -> int:
    # return value
    intResLongest = 0
    setSeenNums = set(nums)
    for n in setSeenNums:
        if (n-1) not in setSeenNums:
            intCounter = 0
            while n + intCounter in setSeenNums:
                intCounter +=1
                intResLongest = max(intResLongest, intCounter)

    return intResLongest

def test_longestConsecutive():
    assert longestConsecutive([100,4,200,1,3,2]) == 4
    assert longestConsecutive([0,3,7,2,5,8,4,6,0,1]) == 9
    assert longestConsecutive([1,0,1,2]) == 3
    assert longestConsecutive([]) == 0
    assert longestConsecutive([1]) == 1
    assert longestConsecutive([1,2,0,1]) == 3
    print("All tests passed.")