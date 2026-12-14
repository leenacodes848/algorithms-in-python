from typing import List
def sumDistinctWinningBorderValues(matrix: List[List[int]], frameSize: int) -> int:
    # # solution 1
    # # initialize key variables
    # rlen, clen = len(matrix), len(matrix[0])
    # k = frameSize

    # # define helper function to get border numbers
    # def getBorderNums(idxRow, idxCol):
    #     frameVals = []
    #     for r in range(frameSize):
    #         for c in range(frameSize):
    #             if r == 0 or r == k-1 or c == 0 or c == k-1:
    #                 frameVals.append(matrix[idxRow+r][idxCol+c])
    #     return frameVals

    # # need the border sum
    # maxBorderSum = None
    # # set of border values that has largest sum
    # winningVals = set()
    # # loop thru row and col on upper left indexes
    # for idxRow in range(rlen - k + 1):
    #     for idxCol in range(clen - k + 1):

    #         # call helper to get border numbers
    #         currBorderNums = getBorderNums(idxRow, idxCol)
    #         # sum up the border numbers and compare it with max sum value
    #         currSum = sum(currBorderNums)
    #         if maxBorderSum is None or currSum > maxBorderSum:
    #             maxBorderSum = sum(currBorderNums)
    #             winningVals = set(currBorderNums)
    #         elif maxBorderSum == currSum:
    #             winningVals.update(currBorderNums)

    # return sum(winningVals)

    # solution 2

    rlen, clen = len(matrix), len(matrix[0])

    def getbordernums(row, col):
        nums = []
        for drow in range(frameSize):
            for dcol in range(frameSize):
                if drow == 0 or drow == frameSize -1 or dcol == 0 or dcol == frameSize -1:
                    nums.append(matrix[row + drow][col + dcol])

        return nums

    maxBorder = None
    distinct = set()

    for r in range(rlen - frameSize + 1):
        for c in range(clen - frameSize + 1):
            currBorderNums = getbordernums(r, c)
            if maxBorder is None or sum(currBorderNums) > sum(maxBorder):
                maxBorder = currBorderNums
                distinct = set(currBorderNums)
            elif sum(currBorderNums) == sum(maxBorder):
                distinct.update(currBorderNums)
    
    return sum(distinct)




def test_sumDistinctWinningBorderValues():
    f = sumDistinctWinningBorderValues

    # --- Smallest inputs ---
    assert f([[5]], 1) == 5                          # 1x1 matrix
    assert f([[-7]], 1) == -7                        # 1x1 negative: don't start max at 0

    # --- frameSize = 1 (frame is a single cell, not 4*(1-1)=0 cells) ---
    assert f([[1, 2, 3], [4, 9, 6], [7, 8, 5]], 1) == 9
    assert f([[9, 1], [2, 9]], 1) == 9               # two tied winners, same value counted once
    assert f([[-5, -2], [-3, -8]], 1) == -2          # all negatives: max must init to -inf/None
    assert f([[3, 7, 7, 2]], 1) == 7                 # single row

    # --- frameSize = 2 (all 4 cells are on the frame) ---
    assert f([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2) == 28   # bottom-right wins: 5+6+8+9
    assert f([[-1, -2, -3], [-4, -5, -6], [-7, -8, -9]], 2) == -12  # negative winning sum
    assert f([[1, 2, 3, 4, 5], [5, 4, 3, 2, 1]], 2) == 15  # wide matrix: all 4 frames tie at 12
    assert f([[1, 2], [3, 4], [5, 6], [7, 8]], 2) == 26    # tall matrix: rows/cols not swapped

    # --- Ties and the "distinct" rule ---
    assert f([[1, 1, 1], [1, 1, 1]], 2) == 1         # overlapping tied frames, one distinct value
    assert f([[1, 2, 1], [2, 1, 2]], 2) == 3         # tied frames -> distinct values {1, 2}
    assert f([[5, 5, 0, 0, 5, 5], [5, 5, 0, 0, 5, 5]], 2) == 5  # two non-overlapping winners
    assert f([[2, 2], [2, 3]], 2) == 5               # duplicates inside one frame -> {2, 3}
    assert f([[4, 4, 4], [4, 4, 4], [4, 4, 4]], 2) == 4    # every frame ties
    assert f([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 2) == 0    # all zeros
    assert f([[5, -5, 5], [-5, 5, -5]], 2) == 0      # both frames sum to 0; distinct {5, -5}

    # --- Interior cells must NOT count (frameSize >= 3) ---
    assert f([[1, 2, 3], [4, 100, 6], [7, 8, 9]], 3) == 40  # frame = whole matrix; 100 excluded
    assert f([[1, 1, 1, 1], [1, 50, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]], 3) == 51  # 50 is on one frame's border
    assert f([[1, 1, 1, 1], [1, 9, 9, 1], [1, 1, 1, 1]], 3) == 10  # two tied 3x3 frames

    # --- Larger mixed case ---
    assert f([[9, 7, 8, 9, 2],
              [3, 6, 4, 2, 8],
              [1, 3, 9, 3, 4],
              [2, 7, 1, 7, 5],
              [2, 2, 3, 9, 8]], 3) == 39