# https://leetcode.com/problems/spiral-matrix/

# Given an m x n matrix, return all elements of the matrix in spiral order.
# Example 1:
# Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
# Output: [1,2,3,6,9,8,7,4,5]
# Example 2:
# Input: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
# Output: [1,2,3,4,8,12,11,10,9,5,6,7]
 
# Constraints:
# m == matrix.length
# n == matrix[i].length
# 1 <= m, n <= 10
# -100 <= matrix[i][j] <= 100

def spiralOrder(matrix: list[list[int]]) -> list[int]:
    # solution 1 
    # first row, last col, last row, first col
    # decrement row and col
    output = []
    left = 0
    right = len(matrix[0])-1

    top = 0
    bottom = len(matrix)-1

    while left <= right and top <=bottom:
        for idx in range(left, right+1):
            output.append(matrix[top][idx])
        top +=1
        for idx in range(top, bottom+1):
            output.append(matrix[idx][right])
        right-=1

        if left > right or top > bottom:
            break

        for idx in reversed(range(left, right+1)):
            output.append(matrix[bottom][idx])
        bottom-=1
        for idx in reversed(range(top, bottom+1)):

            output.append(matrix[idx][left])
        left +=1
    return output    


def test_spiralOrder():
    assert spiralOrder([[1,2,3],[4,5,6],[7,8,9]]) == [1,2,3,6,9,8,7,4,5]
    assert spiralOrder([[1,2,3,4],[5,6,7,8],[9,10,11,12]]) == [1,2,3,4,8,12,11,10,9,5,6,7]
    print("All tests passed.")