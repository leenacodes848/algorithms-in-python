# https://leetcode.com/problems/largest-rectangle-in-histogram/description/
# Given an array of integers heights representing the histogram's bar height where the width of each bar is 1, return the area of the largest rectangle in the histogram.
# Example 1:
# Input: heights = [2,1,5,6,2,3]
# Output: 10
# Explanation: The above is a histogram where width of each bar is 1.
# The largest rectangle is shown in the red area, which has an area = 10 units.
# Example 2:
# Input: heights = [2,4]
# Output: 4
 
# Constraints:
# 1 <= heights.length <= 105
# 0 <= heights[i] <= 104

def largestRectangleArea(heights: list[int]) -> int:
    intResMaxArea = 0
    stackIndexHeightPair = []
    # we need the idx and the value
    # loop thru to the histogram; get the index and the value
    for idxHeight, valHeight in enumerate(heights):
        pointerIdx = idxHeight
        while stackIndexHeightPair and stackIndexHeightPair[-1][1] > valHeight:
            # if there is something in the stack get the max value
            stackIdx, stackHeight = stackIndexHeightPair.pop()

            # compare current max area with height multiplied with width
            intResMaxArea = max(intResMaxArea, stackHeight * (idxHeight - stackIdx))
            pointerIdx = stackIdx
        # push a pair of index and height to the stack
        stackIndexHeightPair.append((pointerIdx, valHeight))

    for idxStack, valStack in stackIndexHeightPair:
        intResMaxArea = max(intResMaxArea, valStack * (len(heights) - idxStack))

    return intResMaxArea

def test_lengthOfLongestSubstring():
    assert largestRectangleArea([2,1,5,6,2,3]) == 10
    assert largestRectangleArea([2,4]) == 4
    print("All tests passed.")