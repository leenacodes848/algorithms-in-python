# https://leetcode.com/problems/cyclically-rotating-a-grid/description/
# You are given an m x n integer matrix grid​​​, where m and n are both even integers, and an integer k.

# The matrix is composed of several layers, which is shown in the below image, where each color is its own layer:
# A cyclic rotation of the matrix is done by cyclically rotating each layer in the matrix. To cyclically rotate a layer once, each element in the layer will take the place of the adjacent element in the counter-clockwise direction. An example rotation is shown below:
# Return the matrix after applying k cyclic rotations to it.

# Example 1:
# Input: grid = [[40,10],[30,20]], k = 1
# Output: [[10,20],[40,30]]
# Explanation: The figures above represent the grid at every state.
# Example 2:
# Input: grid = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]], k = 2
# Output: [[3,4,8,12],[2,11,10,16],[1,7,6,15],[5,9,13,14]]
# Explanation: The figures above represent the grid at every state.
 
# Constraints:
# m == grid.length
# n == grid[i].length
# 2 <= m, n <= 50
# Both m and n are even integers.
# 1 <= grid[i][j] <= 5000
# 1 <= k <= 109

from typing import List

def rotateGrid(grid: List[List[int]], k: int) -> List[List[int]]:
    # solution 1
    # rlen, clen = len(grid), len(grid[0])
    # rings = min(rlen //2 , clen //2)

    # for ring in range(rings):
    #     arrNums = []
    #     top = ring
    #     left = ring
    #     bottom = rlen - ring - 1
    #     right = clen - ring - 1

    #     for a in range(left, right + 1):
    #         arrNums.append(grid[top][a])

    #     for b in range(top + 1, bottom):
    #         arrNums.append(grid[b][right])

    #     for c in range(right, left - 1, -1):
    #         arrNums.append(grid[bottom][c])

    #     for d in range(bottom - 1, top, -1):
    #         arrNums.append(grid[d][left])

    #     intLengthNums = len(arrNums)
    #     intRotate = k % intLengthNums # shrink the rings

    #     arrRotated = arrNums[intRotate:] + arrNums[:intRotate]

    #     intIdx = 0
    #     for a in range(left, right + 1):
    #         grid[top][a] = arrRotated[intIdx]
    #         intIdx +=1

    #     for b in range(top + 1, bottom):
    #         grid[b][right] = arrRotated[intIdx]
    #         intIdx +=1

    #     for c in range(right, left - 1, -1):
    #         grid[bottom][c] = arrRotated[intIdx]
    #         intIdx +=1
        
    #     for d in range(bottom - 1, top, -1):
    #         grid[d][left] = arrRotated[intIdx]
    #         intIdx +=1

    # return grid

    # solution 2
    rlen, clen = len(grid), len(grid[0])
    intLayers = min(rlen // 2, clen // 2)

    for layer in range(intLayers):
        arrRow = []
        arrCol = []
        arrVal = []

        for a in range(layer, rlen - layer -1): # left
            arrRow.append(a)
            arrCol.append(layer)
            arrVal.append(grid[a][layer])

        for b in range(layer, clen - layer - 1): # down
            arrRow.append(rlen - layer - 1)
            arrCol.append(b)
            arrVal.append(grid[rlen - layer - 1][b])

        for a in range(rlen - layer - 1, layer, -1): # right
            arrRow.append(a)
            arrCol.append(clen - layer - 1)
            arrVal.append(grid[a][clen - layer - 1])

        for b in range(clen - layer - 1, layer, -1): # up
            arrRow.append(layer)
            arrCol.append(b)
            arrVal.append(grid[layer][b])

        total = len(arrVal)
        kk = k % total
        for i in range(total):
            idx = (i - kk + total) % total
            grid[arrRow[i]][arrCol[i]] = arrVal[idx]

    return grid

def test_rotateGrid():
    assert rotateGrid([[40,10],[30,20]], 1) == [[10,20],[40,30]]
    assert rotateGrid([[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]], 2) == [[3,4,8,12],[2,11,10,16],[1,7,6,15],[5,9,13,14]]
    print("All tests passed.")