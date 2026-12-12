# https://leetcode.com/problems/rotting-oranges/description/

# You are given an m x n grid where each cell can have one of three values:

# 0 representing an empty cell,
# 1 representing a fresh orange, or
# 2 representing a rotten orange.
# Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.

# Return the minimum number of minutes that must elapse until no cell has a fresh orange. If this is impossible, return -1.

# Example 1:
# Input: grid = [[2,1,1],[1,1,0],[0,1,1]]
# Output: 4

# Example 2:
# Input: grid = [[2,1,1],[0,1,1],[1,0,1]]
# Output: -1
# Explanation: The orange in the bottom left corner (row 2, column 0) is never rotten, because rotting only happens 4-directionally.

# Example 3:
# Input: grid = [[0,2]]
# Output: 0
# Explanation: Since there are already no fresh oranges at minute 0, the answer is just 0.
 

# Constraints:
# m == grid.length
# n == grid[i].length
# 1 <= m, n <= 10
# grid[i][j] is 0, 1, or 2.

from collections import deque

def orangesRotting(grid: list[list[int]]) -> int:
    # return value
    intResMins = 0
    rlen, clen = len(grid), len(grid[0])
    # need to know # of fresh oranges to know if we should return -1
    intFreshOranges = 0

    # bfs to count up mins
    # need queue for bfs traversal
    queueRotten = deque()

    # iterate thru grid
    for r in range(rlen):
        for c in range(clen):
            gridval = grid[r][c]
            if gridval == 1:
                # increment fresh orange count
                intFreshOranges +=1
            if gridval == 2:
                # add to queue if rotten
                queueRotten.append([r, c])

    def bfsSpreadRotten(rRotten, cRotten):
        nonlocal intFreshOranges
        arrDirection = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        for dr, dc in arrDirection:
            rCurr, cCurr = rRotten + dr, cRotten + dc
            # check boundary; continue with next direction if out of bound
            if (
                (rCurr >= rlen) or
                (rCurr < 0) or
                (cCurr >= clen) or
                (cCurr < 0) or 
                grid[rCurr][cCurr] != 1
            ):
                continue
            grid[rCurr][cCurr] = 2
            queueRotten.append([rCurr, cCurr])
            intFreshOranges -= 1


    while queueRotten and intFreshOranges > 0:
        # snapshot of all oranges currently in queue
        # processing all oranges is 1 minute
        for idx in range(len(queueRotten)):
            rRotten, cRotten = queueRotten.popleft()
            bfsSpreadRotten(rRotten, cRotten)
        intResMins += 1

    return intResMins if intFreshOranges == 0 else -1


def test_orangesRotting():
    assert orangesRotting([[2,1,1],[1,1,0],[0,1,1]]) == 4
    assert orangesRotting([[2,1,1],[0,1,1],[1,0,1]]) == -1
    assert orangesRotting([[0,2]]) == 0
    print("All tests passed.")