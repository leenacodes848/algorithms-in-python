 
import random
from typing import List
from collections import Counter
def sumDigitsUntilOne(numbers: List[str]) -> int:
    # # solution 1
    # arrFinalVals = {}
    # for num in numbers:
    #     pt = 0
    #     currSum = 0
    #     while pt < len(num):
    #         currSum += int(num[pt])
    #         if currSum > 9:
    #             temp = str(currSum)
    #             currSum = int(temp[0]) + int(temp[1])
    #         pt +=1

    #     arrFinalVals[currSum] = arrFinalVals.get(currSum, 0) + 1
    # maxCount = 0
    # mode = -1
    # for keyFinal, valCount in arrFinalVals.items():
    #     if valCount > maxCount:
    #         maxCount = valCount
    #         mode = keyFinal
    # return mode

    # solution 2
    counter = Counter()
    for num in numbers:
        s = sum(map(int, num)) # this sums things up
        d = 0 if s == 0 else 1 + (s - 1) % 9
        counter[d] +=1
    return counter.most_common(1)[0][0]


def test_sumDigitsUntilOne():
    # Example from the problem
    assert sumDigitsUntilOne(["1234", "24", "33"]) == 6

    # One number in the list
    assert sumDigitsUntilOne(["5"]) == 5            # already a single digit
    assert sumDigitsUntilOne(["0"]) == 0            # zero stays zero

    # 0 can be the answer
    assert sumDigitsUntilOne(["0", "0", "9"]) == 0

    # Different numbers that end at the same digit
    assert sumDigitsUntilOne(["9", "18", "99", "999"]) == 9
    assert sumDigitsUntilOne(["19", "28", "1"]) == 1     # 19 -> 10 -> 1, 28 -> 10 -> 1
    assert sumDigitsUntilOne(["38", "2", "11"]) == 2     # 38 -> 11 -> 2
    assert sumDigitsUntilOne(["10", "100", "1000", "5"]) == 1

    # Needs 3 rounds of summing
    assert sumDigitsUntilOne(["199", "1", "2"]) == 1     # 199 -> 19 -> 10 -> 1

    # Leading zeros
    assert sumDigitsUntilOne(["007", "7", "16"]) == 7
    assert sumDigitsUntilOne(["00", "0", "5"]) == 0

    # Mode is decided by the counts, not by which value comes first
    assert sumDigitsUntilOne(["1", "2", "2", "3", "3", "3"]) == 3

    # Numbers too big for a 64-bit integer
    assert sumDigitsUntilOne(["99999999999999999999"]) == 9    # 20 nines -> 180 -> 9

    # Very long strings (100,000 digits)
    assert sumDigitsUntilOne(["9" * 100000]) == 9
    assert sumDigitsUntilOne(["5" * 100000, "5", "4"]) == 5

    # Many numbers (120,000 strings) to check speed
    rng = random.Random(7)
    numbers = [str(rng.randint(0, 10**18)) for _ in range(100000)] + ["4"] * 20000
    assert sumDigitsUntilOne(numbers) == 4

    print("all tests passed")