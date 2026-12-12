
from typing import List
def rotateMatrix(matrix: List[List[int]], turns: int) -> List[List[int]]:
    # # solution 1
    # # rotating # where it goes back to being the same
    # # modulo the turns by certain number
    # nTurns = turns % 4
    # rlen = len(matrix)
    
    # nMatrix = [ row[:] for row in matrix]
    # # loop thru cells and if not diagonal switch idxRow and idxCol
    # for _ in range(nTurns):
    #     nxt = [row[:] for row in nMatrix]
    #     for idxRow in range(rlen):
    #         for idxCol in range(rlen):
    #             if idxRow == idxCol or idxRow + idxCol == rlen - 1:
    #                 continue
    #             nxt[idxRow][idxCol] = nMatrix[rlen - 1 - idxCol][idxRow]
    #     nMatrix = nxt
    # return nMatrix

    # solution 2
    rlen = len(matrix)
    result = [row[:] for row in matrix]
    nTurns = turns % 4

    for _ in range(nTurns):
        result = [list(row) for row in zip(*result[::-1])]

    for i in range(rlen):
        result[i][i] = matrix[i][i]
        result[i][rlen - 1 - i] = matrix[i][rlen - 1 - i]

    return result

def test_rotateMatrix():
    assert rotateMatrix([[1,2,3],[4,5,6],[7,8,9]], 1) == [[1,4,3],[8,5,2],[7,6,9]]
    assert rotateMatrix([[0,1,2,0],[3,0,0,4],[5,0,0,6],[0,7,8,0]], 2) == [[0,8,7,0],[6,0,0,5],[4,0,0,3],[0,2,1,0]]
    assert rotateMatrix([[-3,10,0],[20,7,40],[0,30,-3]], 7) == [[-3,40,0],[10,7,30],[0,20,-3]]

    # ---------- 3x3: every turn count ----------
    g3 = [[1,2,3],[4,5,6],[7,8,9]]
    assert rotateMatrix(g3, 0) == [[1,2,3],[4,5,6],[7,8,9]]           # no turns
    assert rotateMatrix(g3, 2) == [[1,8,3],[6,5,4],[7,2,9]]
    assert rotateMatrix(g3, 3) == [[1,6,3],[2,5,8],[7,4,9]]           # = one counterclockwise
    assert rotateMatrix(g3, 4) == [[1,2,3],[4,5,6],[7,8,9]]           # full circle

    # ---------- Tiny grids: everything is on a diagonal ----------
    assert rotateMatrix([[42]], 1) == [[42]]                          # n = 1
    assert rotateMatrix([[-10000]], 10**9) == [[-10000]]
    assert rotateMatrix([[1,2],[3,4]], 1) == [[1,2],[3,4]]            # n = 2: all 4 cells are diagonal
    assert rotateMatrix([[1,2],[3,4]], 3) == [[1,2],[3,4]]

    # ---------- 4x4 with all distinct values (even n, no shared center) ----------
    g4 = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]]
    assert rotateMatrix(g4, 1) == [[1,9,5,4],[14,6,7,2],[15,10,11,3],[13,12,8,16]]
    assert rotateMatrix(g4, 2) == [[1,15,14,4],[12,6,7,9],[8,10,11,5],[13,3,2,16]]
    assert rotateMatrix(g4, 3) == [[1,8,12,4],[3,6,7,15],[2,10,11,14],[13,5,9,16]]

    # ---------- 5x5 with all distinct values (odd n, inner ring + center) ----------
    g5 = [[r*5 + c + 1 for c in range(5)] for r in range(5)]
    assert rotateMatrix(g5, 1) == [[1,16,11,6,5],[22,7,12,9,2],[23,18,13,8,3],[24,17,14,19,4],[21,20,15,10,25]]
    assert rotateMatrix(g5, 2) == [[1,24,23,22,5],[20,7,18,9,16],[15,14,13,12,11],[10,17,8,19,6],[21,4,3,2,25]]
    assert rotateMatrix(g5, 3) == [[1,10,15,20,5],[4,7,14,9,24],[3,8,13,18,23],[2,17,12,19,22],[21,6,11,16,25]]

    # ---------- Duplicates and negatives ----------
    assert rotateMatrix([[5,-1,5],[-1,5,2],[5,2,5]], 1) == [[5,-1,5],[2,5,-1],[5,2,5]]

    # ---------- Huge turn counts (must use turns % 4, not loop 10^9 times) ----------
    assert rotateMatrix(g4, 10**9) == g4                              # 10^9 % 4 == 0
    assert rotateMatrix(g4, 10**9 - 1) == rotateMatrix(g4, 3)         # % 4 == 3
    assert rotateMatrix(g5, 999_999_997) == rotateMatrix(g5, 1)       # % 4 == 1
    assert rotateMatrix(g5, 999_999_998) == rotateMatrix(g5, 2)       # % 4 == 2
