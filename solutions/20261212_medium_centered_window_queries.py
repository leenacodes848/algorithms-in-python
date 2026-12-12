from typing import List

def centeredWindowQueries(operations: List[List[int]]) -> str:
    res = [] # array form of return string; length eq to len(operations)
    obs = []
    seen = set()

    def binary_search(arr, target):
        left, right = 0, len(arr)
        while left < right:
            mid = (right - left) // 2
            if arr[mid] < target:
                left = mid + 1
            else:
                right = mid
        return left

    for op in operations:
        # check obs and add to
        if op[0] == 1:
            x = op[1]
            if x not in seen:
                seen.add(x)
                idx = binary_search(obs, x)
                obs.insert(idx, x)

        elif op[0] == 2:
            x, size = op[1], op[2]
            dist = size - 1
            left, right = x - dist, x + dist
            i = binary_search(obs, left)
            if i < len(obs) and obs[i] <= right:
                res.append("0")
            else:
                res.append("1")
    return "".join(res)


def test_centeredWindowQueries():

    # ---------- Given examples ----------
    assert centeredWindowQueries([[1,3],[2,0,3],[2,1,3],[1,-2],[2,1,2],[2,-3,1]]) == "1011"
    assert centeredWindowQueries([[2,7,1],[1,7],[2,7,1],[2,8,1],[2,9,3],[2,10,3]]) == "10101"
    assert centeredWindowQueries([[1,-1000000000],[1,1000000000],[2,0,1000000000],
                                [2,1,1000000000],[2,-1000000000,1]]) == "100"

    # ---------- No obstacles yet ----------
    assert centeredWindowQueries([[2,0,1]]) == "1"
    assert centeredWindowQueries([[2,5,1000000000]]) == "1"         # huge window, empty line

    # ---------- Placing the same spot twice changes nothing ----------
    assert centeredWindowQueries([[1,5],[1,5],[2,5,1]]) == "0"
    assert centeredWindowQueries([[1,5],[1,5],[2,3,2],[2,3,3]]) == "10"

    # ---------- Window edges are included (off-by-one checks) ----------
    # obstacle at 10; window around 7 with size 4 reaches 10, size 3 stops at 9
    # window around 13 with size 4 reaches 10, size 3 stops at 11
    assert centeredWindowQueries([[1,10],[2,7,4],[2,7,3],[2,13,4],[2,13,3]]) == "0101"
    # same idea on negative numbers, obstacle at -5
    assert centeredWindowQueries([[1,-5],[2,-8,3],[2,-8,4],[2,-2,3],[2,-2,4]]) == "1010"

    # ---------- Order matters: queries only see obstacles placed before them ----------
    assert centeredWindowQueries([[2,0,5],[1,0],[2,0,5],[2,10,5]]) == "101"

    # ---------- Window between two obstacles ----------
    # obstacles at 0 and 10; window 1..9 is clear, anything wider or shifted hits one
    assert centeredWindowQueries([[1,0],[1,10],[2,5,5],[2,5,6],[2,4,5],[2,6,5]]) == "1000"

    # ---------- Extreme coordinates ----------
    assert centeredWindowQueries([[1,1000000000],[2,0,1000000000],[2,1,1000000000]]) == "10"
    assert centeredWindowQueries([[1,-1000000000],[2,-999999999,1],[2,-999999999,2]]) == "10"