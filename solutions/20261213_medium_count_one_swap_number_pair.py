from typing import List
from collections import Counter

def countOneSwapPairs(numbers: List[int]) -> int:
    # # solution 1
    # res = 0
    # seen = Counter()
    
    # for num in numbers:
    #     numstr = str(num)
    #     temp = {numstr}
    #     for i in range(len(numstr)):
    #         for j in range(i+1, len(numstr)):
    #             oneSwapNum = list(numstr)
    #             oneSwapNum[i], oneSwapNum[j] = oneSwapNum[j], oneSwapNum[i]
    #             temp.add("".join(oneSwapNum))

    #     for n in temp:
    #         res += seen[n]

    #     seen[numstr] +=1

    # return res

    # solution 2

    res = 0
    seen = Counter()
    for num in numbers:
        numstr = str(num)
        temp = {numstr}

        for i in range(len(numstr)):

            for j in range(i+1, len(numstr)):
                numlist = list(numstr)
                numlist[i], numlist[j] = numlist[j], numlist[i]
                temp.add("".join(numlist))
            
        for t in temp:
            res += seen[t]

        seen[numstr] +=1
    return res


def test_countOneSwapPairs():
    # --- Examples from the problem ---
    assert countOneSwapPairs([1, 23, 156, 1650, 651, 165, 32]) == 3
    assert countOneSwapPairs([123, 321, 123]) == 3

    # --- Too few numbers to form a pair ---
    assert countOneSwapPairs([]) == 0
    assert countOneSwapPairs([42]) == 0

    # --- Equal numbers count (zero swaps) ---
    assert countOneSwapPairs([7, 7]) == 1
    assert countOneSwapPairs([0, 0]) == 1
    assert countOneSwapPairs([5, 5, 5, 5]) == 6        # every pair counts: 4 choose 2 = 6
    assert countOneSwapPairs([1, 2]) == 0              # single digits, different

    # --- Exactly one swap ---
    assert countOneSwapPairs([12, 21]) == 1
    assert countOneSwapPairs([112, 121, 211]) == 3     # repeated digits: every pair is one swap apart
    assert countOneSwapPairs([1213, 1312, 3211]) == 2  # 1213<->1312 and 1213<->3211; 1312 vs 3211 differ in 3 spots

    # --- Same digits, but needs MORE than one swap ---
    assert countOneSwapPairs([123, 231]) == 0          # 3-way rotation needs 2 swaps
    assert countOneSwapPairs([1234, 4321, 2143]) == 0  # all 4 positions differ

    # --- Differ in 1 or 2 positions, but not a swap ---
    assert countOneSwapPairs([123, 124]) == 0          # one digit changed
    assert countOneSwapPairs([12, 34]) == 0            # two positions differ, digits don't trade places

    # --- Different lengths never pair (no leading zeros) ---
    assert countOneSwapPairs([10, 1]) == 0             # swapping 10 -> "01" is not 1
    assert countOneSwapPairs([100, 1, 10]) == 0
    assert countOneSwapPairs([11, 111]) == 0           # same digit, different lengths

    # --- Duplicates combined with swaps ---
    assert countOneSwapPairs([12, 21, 12, 21]) == 6    # every pair works: 4 choose 2
    assert countOneSwapPairs([123456789, 123456798, 923456781, 123456789]) == 5  # all pairs except 798 vs 781

    # --- Nothing matches ---
    assert countOneSwapPairs([1, 22, 333, 4444]) == 0