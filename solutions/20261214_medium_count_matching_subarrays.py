from typing import List


def countMatchingSubarrays(numbers: List[int], pattern: List[int]) -> int:
    # # solution 1 - brute force
    # # loop numbers and for each number
    # # loop thru pattern to check that each one matches
    # # add 1 to result if it does
    # res = 0
    # for idx in range(0, len(numbers) - len(pattern)):
    #     matches = True
    #     for p in range(len(pattern)):
    #         currNum = numbers[idx + p]
    #         nexNum = numbers[idx + p + 1]
    #         change = pattern[p]
    #         if change == 0 and (currNum > nexNum or currNum < nexNum):
    #             matches = False
    #         elif change == 1 and currNum >= nexNum:
    #             matches = False
    #         elif change == -1 and currNum <= nexNum:
    #             matches = False
    #     if matches:
    #         res +=1
    # return res


    # # solution 2 - optimal KMP algorithm
    # # build out comparison
    # arrComparison = []
    # for idx in range(len(numbers) - 1):
    #     if numbers[idx] < numbers[idx+1]:
    #         arrComparison.append(1)
    #     if numbers[idx] == numbers[idx+1]:
    #         arrComparison.append(0)
    #     if numbers[idx] > numbers[idx+1]:
    #         arrComparison.append(-1)

    # # build out longest prefix
    # lenPattern = len(pattern)
    # arrLongestPrefix = [0] * lenPattern
    # j = 0
    # # loop starting from 1, 
    # # arrLongestPrefix[0] is always 0, 1 card has nothing shorter to reuse
    # for i in range(1, lenPattern):
    #     while j > 0 and pattern[i] != pattern[j]:
    #         j = arrLongestPrefix[j - 1]
    #     if pattern[i] == pattern[j]:
    #         j +=1
    #     arrLongestPrefix[i] = j

    # count = 0
    # j = 0
    # for c in arrComparison:
    #     while j > 0 and c != pattern[j]:
    #         j = arrLongestPrefix[j - 1]
    #     if c == pattern[j]:
    #         j += 1
    #     if j == lenPattern:
    #         count +=1
    #         j = arrLongestPrefix[j - 1]

    # return count

    # # solution 3
    # arrCompare = []
    # for idxNum in range(len(numbers)-1):
    #     num1, num2 = numbers[idxNum], numbers[idxNum+1]
    #     if num1 < num2:
    #         arrCompare.append(1)
    #     elif num1 == num2:
    #         arrCompare.append(0)
    #     elif num1 > num2:
    #         arrCompare.append(-1)

    # lenArrTrack = len(pattern)
    # arrTrack = [0] * lenArrTrack
    # j = 0
    # for i in range(1, len(arrTrack)):
    #     while j > 0 and pattern[i] != pattern[j]:
    #         j = arrTrack[j-1]
    #     if pattern[j] == pattern[i]:
    #         j+=1
    #     arrTrack[i] = j

    # count = 0
    # j=0
    # for i in range(len(arrCompare)):
    #     while j > 0 and pattern[j] != arrCompare[i]:
    #         j = arrTrack[j-1]
    #     if pattern[j] == arrCompare[i]:
    #         j+=1
    #     if j == lenArrTrack:
    #         count += 1
    #         j = arrTrack[j-1]

    # return count

    # solution 4
    c = []
    for idx in range(len(numbers) - 1):
        curr, nxt = numbers[idx], numbers[idx + 1]
        if curr < nxt:
            c.append(1)
        elif curr == nxt:
            c.append(0)
        else:
            c.append(-1)

    
    l = len(pattern)
    track = [0] * l
    j = 0
    for i in range(1, l):
        while j > 0 and pattern[i] != pattern[j]:
            j = track[j-1]
        
        if pattern[i] == pattern[j]:
            j +=1
        
        track[i] = j
        
    count = 0
    j =0
    for i in range(len(c)):
        while j > 0 and pattern[j] != c[i]:
            j = track[j-1]
        if pattern[j] == c[i]:
            j+=1
        if j == l:
            count+=1
            j = track[j - 1]
    
    return count


        

    




def test_brightest_position():
    # From the problem examples
    assert countMatchingSubarrays([1, 2, 3, 4, 5, 6], [1, 1]) == 4
    assert countMatchingSubarrays([1, 4, 4, 1, 3, 5, 5, 3], [1, 0, -1]) == 2

    # Smallest possible input
    assert countMatchingSubarrays([3, 3], [0]) == 1                # equal pair
    assert countMatchingSubarrays([3, 3], [1]) == 0                # equal is not greater

    # Pattern covers the whole array
    assert countMatchingSubarrays([1, 2, 1], [1, -1]) == 1         # whole array matches
    assert countMatchingSubarrays([1, 2, 3], [1, -1]) == 0         # whole array doesn't match

    # All the same direction
    assert countMatchingSubarrays([5, 5, 5, 5], [0]) == 3          # all equal
    assert countMatchingSubarrays([5, 4, 3, 2, 1], [-1, -1, -1]) == 2  # strictly decreasing
    assert countMatchingSubarrays([1, 1, 1], [1]) == 0             # no match at all

    # Matches that overlap or repeat
    assert countMatchingSubarrays([1, 2, 1, 2, 1], [1, -1]) == 2   # overlapping windows
    assert countMatchingSubarrays([1, 2, 2, 3, 3, 4], [1, 0]) == 2 # repeated pattern

    # Tells 0 apart from 1
    assert countMatchingSubarrays([1, 1, 2], [0, 1]) == 1

    # Extreme values
    # assert countMatchingSubarrays([-1000000000, 1000000000, -1000000000], [1, -1]) == 1

    # Large input (catches solutions that are too slow)
    # assert countMatchingSubarrays(list(range(100000)), [1] * 50000) == 50000

    print("All tests passed!")