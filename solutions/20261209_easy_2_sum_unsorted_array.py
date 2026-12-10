# all tests passed
def two_sum(numbers, target):
    # brute force is to compare each number with all numebrs O(n^2) time
    # can't sort because we need ot preserve index
    # better solution is to use a dictionary, only one pass so O(n) time, O(n) space to store all values
    # derive difference and compare it with seen numbers
    
    ## Solution 1
    # res = 0
    # for i in range(len(numbers)):
    #     for j in range(i+1, len(numbers)):
    #         res = numbers[i] + numbers[j]
    #         if res == target:
    #             return [i, j]

    # return []


    ## Solution 2
    # num_map = {}
    # for idx, val in enumerate(numbers):
    #     diff = target - val
    #     if num_map.get(diff, -1) > -1:
    #         return [num_map.get(diff), idx]
        
    #     num_map[val] = idx
    
    
    # return []

    # nummap = {}
    # for idx, val in enumerate(numbers):
    #     diff = target - val
    #     diffidx = nummap.get(diff, -1)
    #     if diffidx > -1:
    #         return [diffidx, idx]

    #     nummap[val] = idx

    # return []

    # solution 3
    
    res = [] # index of the sum
    dictSeen = {}
    for idx, val in enumerate(numbers):
        diff = target - val
        idxDiff = dictSeen.get(diff, -1)
        if idxDiff > -1:
            return [idxDiff, idx]
        
        dictSeen[val] = idx
    
    return [-1, -1]
    

# Example 1
# nums = [31,-12,7,44,-5,19]
# target = 39
# return = [3,4]
# 44 + (-5) = 39, and 44 and -5 are at indexes 3 and 4. Every other pair gives a different total, for example 31 + 7 = 38 and 7 + 19 = 26.

# Example 2
# nums = [10,4,6,6,1,9]
# target = 12
# return = [2,3]
# Slots 2 and 3 each hold a 6, and 6 + 6 = 12. They are separate slots of the array, so taking both is fine, even though the values match.

# Example 3
# nums = [12,-8,30,4,-25]
# target = -33
# return = [1,4]
# -8 + (-25) = -33, using indexes 1 and 4. Every pair that includes 12, 30 or 4 adds up to more than -33.

def test_two_sum():
    assert two_sum([31, -12, 7, 44, -5, 19], 39) == [3, 4]
    assert two_sum([10, 4, 6, 6, 1, 9], 12) == [2, 3]
    assert two_sum([12, -8, 30, 4, -25], -33) == [1, 4]

    # Extra edge cases
    assert two_sum([3, 3], 6) == [0, 1]                 # minimum length, equal values
    assert two_sum([5, 1, 7, 2], 9) == [2, 3]           # pair at the very end
    assert two_sum([4, 8, 1, 2], 3) == [2, 3]           # small values after large ones
    assert two_sum([10**9, 3, -10**9], 0) == [0, 2]     # extreme values, non-adjacent pair

    print("All tests passed!")