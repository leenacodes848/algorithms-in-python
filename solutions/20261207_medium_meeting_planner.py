from typing import List


def meeting_planner(slotsA: List[List[int]], slotsB: List[List[int]], dur: int) -> List[int]:

    # solution 1
    # 2 pointer solution
    pointerA = 0
    pointerB = 0
    res = []
    while pointerA < len(slotsA) and pointerB < len(slotsB):

        startA, endA = slotsA[pointerA][0], slotsA[pointerA][1]
        startB, endB = slotsB[pointerB][0], slotsB[pointerB][1]

        if (startA >= startB and startA + dur <= endB) or (startB >= startA and startB + dur <= endA):
            res.append(max(startA, startB))
            res.append(max(startA, startB) + dur)
            return res
        elif startA >= startB:
            pointerB +=1
        elif startB > startA:
            pointerA +=1

    return res

def test_meeting_planner():
    # input:  slotsA = [[10, 50], [60, 120], [140, 210]]
    # slotsB = [[0, 15], [70, 90]]
    # dur = 15
    # [10,15]
    # output: [70,85]

    assert meeting_planner([[10, 50], [60, 120], [140, 210]], [[0, 15], [70, 90]], 8) == [70, 78]
    assert meeting_planner([[10, 50], [60, 120], [140, 210]], [[0, 15], [60, 70]], 8) == [60, 68]
    assert meeting_planner([[10, 50], [60, 120], [140, 210]], [[0, 15], [60, 70]], 12) == [60, 72]
    assert meeting_planner([[10, 50], [60, 120], [140, 210]], [[0, 15], [60, 70]], 5) == [10, 15]


