# https://leetcode.com/problems/product-of-array-except-self/
# Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i].

# The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.

# You must write an algorithm that runs in O(n) time and without using the division operation.

# Example 1:

# Input: nums = [1,2,3,4]
# Output: [24,12,8,6]
# Example 2:

# Input: nums = [-1,1,0,-3,3]
# Output: [0,0,9,0,0]
 

# Constraints:

# 2 <= nums.length <= 105
# -30 <= nums[i] <= 30
# The input is generated such that answer[i] is guaranteed to fit in a 32-bit integer.


def productExceptSelf(nums: list[int]) -> list[int]:
    # # solution 1
    # # create a new array to hold the final values
    # # get the products on left and right, offset by 1 to exclude the current value

    # resArray = [1] * len(nums)

    # currProduct = 1
    # for idx in range(len(nums)):
    #     resArray[idx] = currProduct
    #     currProduct = nums[idx] * currProduct

    # currProduct = 1
    # for idx in reversed(range(len(nums))):
    #     resArray[idx] = resArray[idx] * currProduct
    #     currProduct = nums[idx] * currProduct

    # return resArray 

    # solution 2
    # one for loop but 2 arrays 
    leftMultiple = 1
    rightMultiple = 1
    leftArr = [0] * len(nums)
    rightArr = [0] * len(nums)

    for i in range(len(nums)):
        j = -i - 1
        leftArr[i] = leftMultiple
        rightArr[j] = rightMultiple

        leftMultiple = leftMultiple * nums[i]
        rightMultiple = rightMultiple * nums[j]

    return [left * right for right, left in zip(leftArr, rightArr)]


def test_productExceptSelf():
    assert productExceptSelf([1,2,3,4]) == [24,12,8,6]
    assert productExceptSelf([-1,1,0,-3,3]) == [0,0,9,0,0]
    print("All tests passed.")