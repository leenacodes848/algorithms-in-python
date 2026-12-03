# https://leetcode.com/problems/number-of-islands/

# Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.

# An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.

# Example 1:

# Input: grid = [
#   ["1","1","1","1","0"],
#   ["1","1","0","1","0"],
#   ["1","1","0","0","0"],
#   ["0","0","0","0","0"]
# ]
# Output: 1
# Example 2:

# Input: grid = [
#   ["1","1","0","0","0"],
#   ["1","1","0","0","0"],
#   ["0","0","1","0","0"],
#   ["0","0","0","1","1"]
# ]
# Output: 3
 

# Constraints:

# m == grid.length
# n == grid[i].length
# 1 <= m, n <= 300
# grid[i][j] is '0' or '1'.

def numIslands(grid: list[list[str]]) -> int:

    # # solution 1
    # # for each cell, do a dfs if neighbor is unvisited
    # # time O(m*n), space is O(1)
    # count = 0
    # row_len = len(grid)
    # col_len = len(grid[0])

    # def dfs(row, col):
    #     if row >= row_len or row < 0 or col >= col_len or col < 0 or grid[row][col] != "1":
    #         return
        
    #     grid[row][col] = "0"
    #     for nrow, ncol in [(row+1, col), (row-1, col), (row, col+1), (row, col-1)]:
    #         dfs(nrow, ncol)

    # for row in range(row_len):
    #     for col in range(col_len):
    #         if grid[row][col] == "1":
    #             count+=1
    #             dfs(row, col)
    # return count

    # solution 2
    # for each cell, run a dfs and mark as 0 so all cells gets traversed once
    rescount = 0
    rlen = len(grid)
    clen = len(grid[0])

    def dfsgrid(row, col):
        # boundary check
        if row >= rlen or row < 0 or col >= clen or col < 0 or grid[row][col] != "1":
            return
        # set cell value to 0 and then dfs for adjacent cells
        grid[row][col] = "0"
        for nr, nc in [(row, col +1), (row, col - 1), (row + 1, col), (row -1, col)]:
            dfsgrid(nr, nc)

    # loop thru all cells
    for r in range(rlen):
        for c in range(clen):
            if grid[r][c] == "1":
                rescount += 1
                dfsgrid(r, c)

    return rescount

def test_numIslands():
    assert numIslands([
        ["1","1","1","1","0"],
        ["1","1","0","1","0"],
        ["1","1","0","0","0"],
        ["0","0","0","0","0"]
    ]) == 1
    assert numIslands([
        ["1","1","0","0","0"],
        ["1","1","0","0","0"],
        ["0","0","1","0","0"],
        ["0","0","0","1","1"]
    ]) == 3
    print("All tests passed.")