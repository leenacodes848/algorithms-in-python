
# https://leetcode.com/problems/rotating-the-box/description/
# You are given an m x n matrix of characters boxGrid representing a side-view of a box. Each cell of the box is one of the following:
# A stone '#'
# A stationary obstacle '*'
# Empty '.'
# The box is rotated 90 degrees clockwise, causing some of the stones to fall due to gravity. Each stone falls down until it lands on an obstacle, another stone, or the bottom of the box. Gravity does not affect the obstacles' positions, and the inertia from the box's rotation does not affect the stones' horizontal positions.

# It is guaranteed that each stone in boxGrid rests on an obstacle, another stone, or the bottom of the box.
# Return an n x m matrix representing the box after the rotation described above.

# Example 1:
# Input: boxGrid = [["#",".","#"]]
# Output: [["."],
#          ["#"],
#          ["#"]]
# Example 2:
# Input: boxGrid = [["#",".","*","."],
#               ["#","#","*","."]]
# Output: [["#","."],
#          ["#","#"],
#          ["*","*"],
#          [".","."]]
# Example 3:
# Input: boxGrid = [["#","#","*",".","*","."],
#               ["#","#","#","*",".","."],
#               ["#","#","#",".","#","."]]
# Output: [[".","#","#"],
#          [".","#","#"],
#          ["#","#","*"],
#          ["#","*","."],
#          ["#",".","*"],
#          ["#",".","."]]
 

# Constraints:

# m == boxGrid.length
# n == boxGrid[i].length
# 1 <= m, n <= 500
# boxGrid[i][j] is either '#', '*', or '.'.

def rotateTheBox(boxGrid: list[list[str]]) -> list[list[str]]:

    # # solution 1
    # # returned result
    # arrRes = []

    # # get the length of the row and the column
    # rlen, clen = len(boxGrid), len(boxGrid[0])
    # # for loop thru thru length of row length
    # for r in range(rlen):
    #     # set i as the pointer for moving stones
    #     # it starts at the end of the column
    #     i = clen - 1
    #     for c in reversed(range(clen)):
    #         # if you hit a stone, swap
    #         if boxGrid[r][c] == "#":
    #             boxGrid[r][c], boxGrid[r][i] = boxGrid[r][i], boxGrid[r][c]
    #             i -= 1
    #         # if you hit an obstacle move i pointer to the left of obstacle
    #         elif boxGrid[r][c] == "*":
    #             i = c - 1

    # # loop thru range of column length
    # for c in range(clen):
    #     # create a new array for each column
    #     arrNewCol = [] 
    #     ## loop thru the rows in reverse
    #     ## append value in each cell to new array
    #     for r in reversed(range(rlen)): 
    #         arrNewCol.append(boxGrid[r][c])
    #     # append the new column to the result array
    #     arrRes.append(arrNewCol) 

    # return arrRes

    # solution 2
    # rotate the box when updating the values# get the length of the row and the column
    rlen, clen = len(boxGrid), len(boxGrid[0])

    # returned result
    arrRes = [["."] * rlen for _ in range(clen)]

    # for loop thru thru length of row length
    for r in range(rlen):
        # set i as the pointer for moving stones
        # it starts at the end of the column
        i = clen - 1
        for c in reversed(range(clen)):
            # if you hit a stone, swap
            if boxGrid[r][c] == "#":
                # update rotation in place
                arrRes[i][rlen - r - 1] = "#"
                i -= 1
            # if you hit an obstacle move i pointer to the left of obstacle
            elif boxGrid[r][c] == "*":
                # update rotation in place
                arrRes[c][rlen - r - 1] = "*"
                i = c - 1
    return arrRes


def test_rotateTheBox():
    assert rotateTheBox([["#",".","#"]]) == [["."], ["#"], ["#"]]
    assert rotateTheBox([["#",".","*","."], ["#","#","*","."]]) == [["#","."], ["#","#"], ["*","*"], [".","."]]
    assert rotateTheBox([["#","#","*",".","*","."], ["#","#","#","*",".","."], ["#","#","#",".","#","."]]) == [[".","#","#"], [".","#","#"], ["#","#","*"], ["#","*","."], ["#",".","*"], ["#",".","."]]
    print("All tests passed.")