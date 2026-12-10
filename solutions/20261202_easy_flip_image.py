# Given an n x n binary matrix image, flip the image horizontally, then invert it, and return the resulting image.

# To flip an image horizontally means that each row of the image is reversed.

# For example, flipping [1,1,0] horizontally results in [0,1,1].
# To invert an image means that each 0 is replaced by 1, and each 1 is replaced by 0.

# For example, inverting [0,1,1] results in [1,0,0].
 

# Example 1:

# Input: image = [[1,1,0],[1,0,1],[0,0,0]]
# Output: [[1,0,0],[0,1,0],[1,1,1]]
# Explanation: First reverse each row: [[0,1,1],[1,0,1],[0,0,0]].
# Then, invert the image: [[1,0,0],[0,1,0],[1,1,1]]
# Example 2:

# Input: image = [[1,1,0,0],[1,0,0,1],[0,1,1,1],[1,0,1,0]]
# Output: [[1,1,0,0],[0,1,1,0],[0,0,0,1],[1,0,1,0]]
# Explanation: First reverse each row: [[0,0,1,1],[1,0,0,1],[1,1,1,0],[0,1,0,1]].
# Then invert the image: [[1,1,0,0],[0,1,1,0],[0,0,0,1],[1,0,1,0]]

def flipAndInvertImage(image: list[list[int]]) -> list[list[int]]:
    # # solution 1
    # # use XOR to change 0 to 1 and 1 to a 0
    # res = []
    # for r in image:
    #     # reverse the row
    #     r.reverse()
    #     # flip the value
    #     res.append([x^1 for x in r])
    # return res

    # solution 2
    # swap the values
    # for r in image:
    #     left = 0
    #     right = len(r) - 1
    #     while left <= right:
    #         r[left], r[right] = 1 - r[right], 1 - r[left]
    #         left += 1
    #         right -= 1
    # return image

    for listRow in image:
        ptLeft = 0
        ptRight = len(listRow)-1
        while ptLeft <= ptRight:
            listRow[ptLeft], listRow[ptRight] = 1-listRow[ptRight], 1-listRow[ptLeft]
            ptLeft += 1
            ptRight -=1
    
    return image



def test_flipAndInvertImage():
    assert flipAndInvertImage([[1,1,0],[1,0,1],[0,0,0]]) == [[1,0,0],[0,1,0],[1,1,1]]
    assert flipAndInvertImage([[1,1,0,0],[1,0,0,1],[0,1,1,1],[1,0,1,0]]) == [[1,1,0,0],[0,1,1,0],[0,0,0,1],[1,0,1,0]]
    print("All tests passed.")
