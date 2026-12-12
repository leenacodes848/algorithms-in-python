from typing import List
def countOverlappingPairs(centers: List[List[int]]) -> int:
    res = 0
    dictCoord = {}
    for xCoord, yCoord in centers:

        res += dictCoord.get((xCoord, yCoord), 0)
        nextTo = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        for xNext, yNext in nextTo:
            res += dictCoord.get((xCoord + xNext, yCoord + yNext), 0)

        dictCoord[(xCoord, yCoord)] = dictCoord.get((xCoord, yCoord), 0) + 1
        for xNext, yNext in nextTo:
            dictCoord[(xCoord + xNext, yCoord + yNext)] = dictCoord.get((xCoord + xNext, yCoord + yNext), 0) + 1
        
    return res



def test_countOverlappingPairs():
    # --- Basic cases ---
    assert countOverlappingPairs([[0, 0]]) == 0                    # one crystal, no pairs
    assert countOverlappingPairs([[0, 0], [1, 1]]) == 1            # clearly overlapping
    assert countOverlappingPairs([[0, 0], [3, 0]]) == 0            # too far apart
    assert countOverlappingPairs([[0, 0], [2, 3]]) == 0            # close in x, too far in y

    # --- Touching counts ("share at least one point") ---
    assert countOverlappingPairs([[0, 0], [2, 0]]) == 1            # edges touch
    assert countOverlappingPairs([[0, 0], [2, 2]]) == 1            # only the corners touch
    assert countOverlappingPairs([[0, 0], [0, 2], [0, 4], [0, 6]]) == 3  # chain: neighbours only

    # --- Duplicates (each copy is its own crystal) ---
    assert countOverlappingPairs([[1, 1], [1, 1]]) == 1
    assert countOverlappingPairs([[1, 1], [1, 1], [1, 1]]) == 3    # 3 choose 2

    # --- Mixed layouts ---
    assert countOverlappingPairs([[0, 0], [2, 0], [4, 0]]) == 2    # the two outer ones don't touch
    assert countOverlappingPairs([[0, 0], [2, 2], [-2, -2], [2, -2], [-2, 2]]) == 4  # centre touches 4 corners
    assert countOverlappingPairs([[0, 0], [1, 2], [2, 1], [3, 3], [5, 0]]) == 5
    assert countOverlappingPairs([[-5, -5], [-3, -4], [10, 10], [12, 12], [100, 100]]) == 2  # negatives, separate groups
    assert countOverlappingPairs([[10**9, 10**9], [10**9 - 2, 10**9], [-10**9, -10**9]]) == 1  # huge coordinates

    # --- Larger inputs ---
    assert countOverlappingPairs([[i, j] for i in range(50) for j in range(50)]) == 28518  # 2,500 crystals, 1 apart
    assert countOverlappingPairs([[2 * i, 0] for i in range(100000)]) == 99999             # 100k in a line, each touches the next
    assert countOverlappingPairs([[3 * i, 0] for i in range(100000)]) == 0                 # 100k in a line, no touches

    print("All tests passed.")