# https://leetcode.com/problems/restore-the-array-from-adjacent-pairs/description/
# There is an integer array nums that consists of n unique elements, but you have forgotten it. However, you do remember every pair of adjacent elements in nums.

# You are given a 2D integer array adjacentPairs of size n - 1 where each adjacentPairs[i] = [ui, vi] indicates that the elements ui and vi are adjacent in nums.

# It is guaranteed that every adjacent pair of elements nums[i] and nums[i+1] will exist in adjacentPairs, either as [nums[i], nums[i+1]] or [nums[i+1], nums[i]]. The pairs can appear in any order.

# Return the original array nums. If there are multiple solutions, return any of them.

# Example 1:
# Input: adjacentPairs = [[2,1],[3,4],[3,2]]
# Output: [1,2,3,4]
# Explanation: This array has all its adjacent pairs in adjacentPairs.
# Notice that adjacentPairs[i] may not be in left-to-right order.

# Example 2:
# Input: adjacentPairs = [[4,-2],[1,4],[-3,1]]
# Output: [-2,4,1,-3]
# Explanation: There can be negative numbers.
# Another solution is [-3,1,4,-2], which would also be accepted.
# Example 3:

# Input: adjacentPairs = [[100000,-100000]]
# Output: [100000,-100000]

# Constraints:
# nums.length == n
# adjacentPairs.length == n - 1
# adjacentPairs[i].length == 2
# 2 <= n <= 105
# -105 <= nums[i], ui, vi <= 105
# There exists some nums that has adjacentPairs as its pairs.

from collections import defaultdict

def restoreArray(adjacentPairs: list[list[int]]) -> list[int]:
    # solution 1
    # return value
    listRes = []
    # use a adjacency list to map undirected edges
    dictAdjList = defaultdict(list)
    for start, end in adjacentPairs:
        dictAdjList[start].append(end)
        dictAdjList[end].append(start)
    
    # grab the first node where there is only 1 edge node
    nodeCurr, nodeEnd = [ node for (node, children) in dictAdjList.items() if len(children) == 1]

    nodePrev = None
    # as long as current node is not the end node we keep running
    while nodeCurr != nodeEnd:
        # append the current node to result list
        listRes.append(nodeCurr)
        # loop thru the list with nodes attached to current node
        for num in dictAdjList[nodeCurr]:
            # assign the variable if node from adjacency list
            # as long as num is not the previous node so you don't backtrack
            if num != nodePrev:
                nodePrev, nodeCurr = nodeCurr, num
                break
    
    # finally append the last node
    listRes.append(nodeEnd)
    return listRes

def test_restoreArray():
    assert restoreArray([[2,1],[3,4],[3,2]]) == [1,2,3,4]
    assert restoreArray([[4,-2],[1,4],[-3,1]]) == [-2,4,1,-3]
    assert restoreArray([[100000,-100000]]) == [100000,-100000]
    print("All tests passed.")