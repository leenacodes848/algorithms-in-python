
from typing import List
from collections import deque
def checkInTimes(arrivalTimes: List[int]) -> List[int]:

    # # solution 1
    # res = []
    # arrTimeFinished = []
    # idxFrontOfLine = 0
    # timeDeskFree = 0

    # for arrivedAt in arrivalTimes:
    #     # move idx to right position of line to exclude finished checkins
    #     while idxFrontOfLine < len(arrTimeFinished) and arrTimeFinished[idxFrontOfLine] <= arrivedAt:
    #         idxFrontOfLine +=1

    #     # get number of people still in line by
    #     # chopping off the people from
    #     # length of all the expected finish time 
    #     numInLine = len(arrTimeFinished) - idxFrontOfLine

    #     if numInLine > 10:
    #         # more than 10 people, person leaves without getting added
    #         res.append(-1)
    #     else:
    #         timeToService = max(arrivedAt, timeDeskFree)
    #         timeDeskFree = timeToService + 30
    #         arrTimeFinished.append(timeDeskFree)
    #         res.append(timeToService)
        
    # return res

    # # solution 2
    # res = []
    # finishTimes = deque()
    # deskFreeAt = 0

    # for arriveTime in arrivalTimes:
    #     if finishTimes and finishTimes[0] <= arriveTime:
    #         finishTimes.popleft()

    #     if len(finishTimes) > 10:
    #         res.append(-1)

    #     else:
    #         startTime = max(arriveTime, deskFreeAt)
    #         deskFreeAt = startTime + 30
    #         finishTimes.append(deskFreeAt)
    #         res.append(startTime)
        
    # return res

    #solution 3
    res = []
    finishTime = deque()
    deskFreeAt = 0
    for a in arrivalTimes:
        if finishTime and finishTime[0] <= a:
            finishTime.popleft()

        if len(finishTime) > 10:
            res.append(-1)
        else:
            startTime = max(a, deskFreeAt)
            deskFreeAt = startTime + 30
            finishTime.append(deskFreeAt)
            res.append(startTime)
    return res


# Example 1
# arrivalTimes = [0, 0, 0]
# return = [0, 30, 60]
# Person 0 arrives at time 0, the desk is free, and they start at 0 and finish at 30. Person 1 arrives at 0, waits, and starts at 30. Person 2 starts at 60. There are never more than 10 people in the system, so nobody leaves. The answer is [0, 30, 60].

# Constraints
# 1 <= arrivalTimes.length <= 2 * 10^5
# 0 <= arrivalTimes[i] <= 2 * 10^9
# arrivalTimes is sorted in non-decreasing order.
# A person leaves when more than 10 people are already in the system, counting people who wait and the person being checked in.
# A person who leaves is shown as -1. A start time is never negative, so -1 is never a real start time.
def test_checkInTimes():
    assert checkInTimes([0, 0, 0]) == [0, 30, 60]
    assert checkInTimes([0] * 11) == [0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300]

    assert checkInTimes([0] * 12) == [0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, -1]

    assert checkInTimes([0] * 13) == [0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, -1, -1]

    assert checkInTimes([10] * 11) == [10, 40, 70, 100, 130, 160, 190, 220, 250, 280, 310]
    assert checkInTimes([10] * 12) == [10, 40, 70, 100, 130, 160, 190, 220, 250, 280, 310, -1]

    assert checkInTimes([1, 2, 3]) == [1, 31, 61]

    assert checkInTimes([0, 10, 70]) == [0, 30, 70]

    assert checkInTimes([0, 30]) == [0, 30]

    assert checkInTimes([0] * 11 + [29, 30]) == [0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, -1, 330]

    assert checkInTimes([5]) == [5]