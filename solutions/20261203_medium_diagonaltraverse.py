# https://leetcode.com/problems/diagonal-traverse/description/
# Given an m x n matrix mat, return an array of all the elements of the array in a diagonal order.
# Example 1:
# Input: mat = [[1,2,3],[4,5,6],[7,8,9]]
# Output: [1,2,4,7,5,3,6,8,9]

# Example 2:
# Input: mat = [[1,2],[3,4]]
# Output: [1,2,3,4]
 
# Constraints:
# m == mat.length
# n == mat[i].length
# 1 <= m, n <= 104
# 1 <= m * n <= 104
# -105 <= mat[i][j] <= 105

def findDiagonalOrder(mat: list[list[int]]) -> list[int]:
    # # solution 1
    # # return array of integers
    # arrRes = []

    # # if matrix is empty return empty array
    # if not (mat or mat[0]):
    #     return []

    # # set variables for row length, column length, row pointer, column pointer
    # rlen, clen = len(mat), len(mat[0])
    # rPointer, cPointer = 0, 0

    # for _ in range(rlen * clen):
    #     # append the value at current pointer
    #     arrRes.append(mat[rPointer][cPointer])
    #     # assign the value for next pointer coordinates
    #     # if it's even
    #     if (rPointer + cPointer) % 2 == 0:
    #         if cPointer == clen - 1:
    #             rPointer += 1
    #         elif rPointer == 0:
    #             cPointer += 1
    #         else:
    #             rPointer -= 1
    #             cPointer += 1

    #     # if it's odd
    #     else:
    #         if rPointer == rlen - 1:
    #             cPointer += 1
    #         elif cPointer == 0:
    #             rPointer += 1
    #         else:
    #             rPointer += 1
    #             cPointer -= 1
    # return arrRes

    # solution 2
    # return array of integers
    arrRes = []
    dictSumIdx = {}
    for i in range(len(mat)):
        for j in range(len(mat[i])):
            if i + j not in dictSumIdx:
                # create key and assign array with cell value
                dictSumIdx[i+j] = [mat[i][j]]
            else:
                # add elements
                dictSumIdx[i+j].append(mat[i][j])

    for key, values in dictSumIdx.items():
        if key % 2 == 0:
            arrRes.extend(reversed(values))
        else:
            arrRes.extend(values)
        
    return arrRes


def test_findDiagonalOrder():
    assert findDiagonalOrder([[1,2,3],[4,5,6],[7,8,9]]) == [1,2,4,7,5,3,6,8,9]
    assert findDiagonalOrder([[1,2],[3,4]]) == [1,2,3,4]
    print("All tests passed.")