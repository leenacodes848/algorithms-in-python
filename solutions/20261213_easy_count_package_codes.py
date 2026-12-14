from typing import List
def countPackageCodes(packageCodes: List[int]) -> int:
    # # solution 1
    # resCount = 0

    # for num in packageCodes:
    #     isDividByThree = num % 3 == 0
    #     numSevens = 0

    #     strNum = str(num)
    #     for i in range(len(strNum)):
    #         if strNum[i] == '7':
    #             numSevens +=1

    #     if isDividByThree and numSevens >= 2:
    #         resCount +=1

    # return resCount

    # solution 2
    resCount = 0

    def numSevens(n):
        countSeven = 0

        while n > 0:
            if n % 10 == 7:
                countSeven += 1
            n = n//10

        return countSeven

    for num in packageCodes:
        if num % 3 ==0 and numSevens(num) >= 2:
            resCount +=1
    return resCount


def test_countPackageCodes():
    # --- Examples from the problem ---
    assert countPackageCodes([3777, 717, 15, 41]) == 2
    assert countPackageCodes([27, 77, 777, 1707, 70707]) == 3
    assert countPackageCodes([57, 75, 7]) == 0

    # --- Small edge cases ---
    assert countPackageCodes([3]) == 0            # divisible by 3, but no 7s
    assert countPackageCodes([7]) == 0            # one 7, not divisible by 3
    assert countPackageCodes([77]) == 0           # two 7s, but not divisible by 3
    assert countPackageCodes([777]) == 1          # both conditions hold
    assert countPackageCodes([717, 717, 717]) == 3  # duplicates each count separately

    # --- Where the 7s sit ---
    assert countPackageCodes([177, 771, 717]) == 3  # 7s together, apart, at the start or end
    assert countPackageCodes([100000077]) == 1      # 7s at the very end, zeros in between

    # --- Large values (up to 10^9) ---
    assert countPackageCodes([1000000000]) == 0     # the maximum value
    assert countPackageCodes([777777777]) == 1      # nine 7s
    assert countPackageCodes([777777771]) == 1      # many 7s plus another digit
    assert countPackageCodes([977777777]) == 0      # many 7s, but not divisible by 3
    assert countPackageCodes([707070707]) == 0      # five 7s, but not divisible by 3

    # --- Full-size inputs (1000 codes) ---
    assert countPackageCodes(list(range(1, 1001))) == 7  # every number from 1 to 1000
    assert countPackageCodes([777] * 1000) == 1000
    assert countPackageCodes([10**9] * 1000) == 0

    print("All tests passed!")