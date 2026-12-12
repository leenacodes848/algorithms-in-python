from typing import List

def totalFishCaught(fishSizes: List[int], baitSizes: List[int]) -> int:

    sortedFish = sorted(fishSizes, key=lambda x: -x)
    sortedBait = sorted(baitSizes, key=lambda x: -x)

    pointerFish = 0
    caughtNum = 0
    for b in sortedBait:
        used = 0
        while used < 3 and pointerFish < len(fishSizes) and sortedFish[pointerFish] > b:
            caughtNum += 1
            used += 1
            pointerFish += 1

    return caughtNum

    

def test_totalFishCaught():
    # --- Examples from the problem ---
    assert totalFishCaught([5, 2, 9, 4, 7], [4, 6]) == 3
    assert totalFishCaught([8, 3, 6, 5, 8], [1]) == 3
    assert totalFishCaught([4, 10, 4], [10, 4]) == 1
    assert totalFishCaught([12, 3, 7, 10, 2, 11, 8, 15, 5], [2, 9, 6, 9]) == 8

    # --- Small edge cases ---
    assert totalFishCaught([5], [5]) == 0                 # equal sizes: no catch
    assert totalFishCaught([6], [5]) == 1                 # single fish, just larger
    assert totalFishCaught([1, 2, 3], [10]) == 0          # bait bigger than every fish
    assert totalFishCaught([7, 7, 7], [7, 7, 7]) == 0     # all equal, nothing caught

    # --- The 3-fish limit per bait ---
    assert totalFishCaught([10, 10, 10, 10], [9, 9]) == 4             # 3 + 1
    assert totalFishCaught([10, 10, 10, 10, 10, 10, 10], [9, 9]) == 6 # both baits max out, 1 fish left
    assert totalFishCaught([5, 6, 7, 8], [4]) == 3                    # one bait, 4 eligible fish

    # --- Order and greedy behavior ---
    assert totalFishCaught([100, 1, 1, 1], [50, 1]) == 1              # small fish never beat bait 1
    assert totalFishCaught([2, 3, 4, 5, 6, 7], [1, 5]) == 5           # baits given smallest-first
    assert totalFishCaught([20, 19, 18, 17, 3, 2], [16, 1, 1]) == 6   # big bait takes 3, small baits share the rest
    assert totalFishCaught([1000000000, 999999999], [999999998]) == 2 # large values

    # --- Performance (should finish in about a second or less) ---
    assert totalFishCaught(list(range(1, 100001)), [1] * 100000) == 99999
    assert totalFishCaught([10**9] * 100000, [10**9] * 100000) == 0
    assert totalFishCaught([10**9] * 100000, [1] * 100) == 300

    print("All tests passed!")