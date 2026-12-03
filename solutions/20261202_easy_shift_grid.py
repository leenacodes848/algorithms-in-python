# https://leetcode.com/problems/shift-2d-grid/description/
# Given a 2D grid of size m x n and an integer k. You need to shift the grid k times.

# In one shift operation:
# Element at grid[i][j] moves to grid[i][j + 1].
# Element at grid[i][n - 1] moves to grid[i + 1][0].
# Element at grid[m - 1][n - 1] moves to grid[0][0].
# Return the 2D grid after applying shift operation k times.

# Example 1:
# Input: grid = [[1,2,3],[4,5,6],[7,8,9]], k = 1
# Output: [[9,1,2],[3,4,5],[6,7,8]]
# Example 2:
# Input: grid = [[3,8,1,9],[19,7,2,5],[4,6,11,10],[12,0,21,13]], k = 4
# Output: [[12,0,21,13],[3,8,1,9],[19,7,2,5],[4,6,11,10]]
# Example 3:
# Input: grid = [[1,2,3],[4,5,6],[7,8,9]], k = 9
# Output: [[1,2,3],[4,5,6],[7,8,9]]

# Constraints:
# m == grid.length
# n == grid[i].length
# 1 <= m <= 50
# 1 <= n <= 50
# -1000 <= grid[i][j] <= 1000
# 0 <= k <= 100

def shiftGrid(grid: list[list[int]], k: int) -> list[list[int]]:
    rlen, clen = len(grid), len(grid[0])

    res = [[0] * clen for _ in range(rlen)]

    # map values from 3d to 2d grid
    def from3dto2d(rIdx, cIdx):
        return rIdx * clen + cIdx
    # map values from 2d to 3d
    def from2dto3d(idx):
        return [ idx // clen, idx % clen]

    for r in range(rlen):
        for c in range(clen):
            idxIn2d = (from3dto2d(r, c) + k) % (rlen * clen)
            rval, cval = from2dto3d(idxIn2d)
            res[rval][cval] = grid[r][c]
    return res


def test_shiftGrid():
    assert shiftGrid([[1,2,3],[4,5,6],[7,8,9]], 1) == [[9,1,2],[3,4,5],[6,7,8]]
    assert shiftGrid([[3,8,1,9],[19,7,2,5],[4,6,11,10],[12,0,21,13]], 4) == [[12,0,21,13],[3,8,1,9],[19,7,2,5],[4,6,11,10]]
    assert shiftGrid([[1,2,3],[4,5,6],[7,8,9]], 9) == [[1,2,3],[4,5,6],[7,8,9]]
    print("All tests passed.")