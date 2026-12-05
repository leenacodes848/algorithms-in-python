# https://leetcode.com/problems/pairs-of-songs-with-total-durations-divisible-by-60/
# You are given a list of songs where the ith song has a duration of time[i] seconds.
# Return the number of pairs of songs for which their total duration in seconds is divisible by 60. Formally, we want the number of indices i, j such that i < j with (time[i] + time[j]) % 60 == 0.

# Example 1:

# Input: time = [30,20,150,100,40]
# Output: 3
# Explanation: Three pairs have a total duration divisible by 60:
# (time[0] = 30, time[2] = 150): total duration 180
# (time[1] = 20, time[3] = 100): total duration 120
# (time[1] = 20, time[4] = 40): total duration 60
# Example 2:

# Input: time = [60,60,60]
# Output: 3
# Explanation: All three pairs have a total duration of 120, which is divisible by 60.


# Constraints:
# 1 <= time.length <= 6 * 104
# 1 <= time[i] <= 500

def numPairsDivisibleBy60(time: list[int]) -> int:
    # # solution 1
    # # sorts in songs into 60 buckets and counts

    # intRes = 0
    # arrMinSlots = [0] * 60

    # # iterate through the songs and sort into buckets
    # for intSongMin in time:
    #     arrMinSlots[intSongMin % 60] += 1
    
    # # iterate through the buckets and count up the pairs
    # for i in range(1, 30):
    #     intRes += arrMinSlots[i] * arrMinSlots[60 - i]
    
    # # count the pairs of songs that are both 0 or both 30 minutes long
    # return (intRes + arrMinSlots[0] * (arrMinSlots[0] - 1 ) // 2 + arrMinSlots[30] * (arrMinSlots[30] - 1) // 2)

    # solution 2
    dictCount = {}
    intResPairs = 0

    for intSongTime in time:
        intRemain = intSongTime % 60

        if intRemain == 0:
            intResPairs += dictCount.get(0, 0)
        else:
            intResPairs += dictCount.get(60 - intRemain, 0)

        if intRemain in dictCount:
            dictCount[intRemain] += 1
        else:
            dictCount[intRemain] = 1

    return intResPairs


def test_numPairsDivisibleBy60():
    assert numPairsDivisibleBy60([30,20,150,100,40]) == 3
    assert numPairsDivisibleBy60([60,60,60]) == 3
    print("All tests passed.")