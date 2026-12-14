# https://leetcode.com/problems/transpose-matrix/
# Given a 2D integer array matrix, return the transpose of matrix.

# The transpose of a matrix is the matrix flipped over its main diagonal, switching the matrix's row and column indices.

# Example 1:

# Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
# Output: [[1,4,7],[2,5,8],[3,6,9]]
# Example 2:

# Input: matrix = [[1,2,3],[4,5,6]]
# Output: [[1,4],[2,5],[3,6]]
 
# Constraints:

# m == matrix.length
# n == matrix[i].length
# 1 <= m, n <= 1000
# 1 <= m * n <= 105
# -109 <= matrix[i][j] <= 109

def transpose(matrix: list[list[int]]) -> list[list[int]]:
    # # solution 1
    # # create a res with matrix filled with 0s

    # res = [[0] * len(matrix) for _ in range(len(matrix[0]))]

    # # now we just swap the values 
    # for r in range(len(matrix)):
    #     for c in range(len(matrix[0])):
    #         res[c][r] = matrix[r][c]
    # return res

    # solution 2
    # res = []
    # for c in range(len(matrix[0])):
    #     temp = []
    #     for r in range(len(matrix)):
    #         temp.append(matrix[r][c])
        
    #     res.append(temp)
    # return res

    # solution 3
    res = [[0] * len(matrix) for _ in range(len(matrix[0]))]
    for r in range(len(matrix)):
        for c in range(len(matrix[0])):
            res[c][r] = matrix[r][c]
    
    return res



def test_transpose():
    assert transpose([[1,2,3],[4,5,6],[7,8,9]]) == [[1,4,7],[2,5,8],[3,6,9]]
    assert transpose([[1,2,3],[4,5,6]]) == [[1,4],[2,5],[3,6]]
    print("All tests passed.")