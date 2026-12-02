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

    nummap = {}
    for idx, val in enumerate(numbers):
        diff = target - val
        diffidx = nummap.get(diff, -1)
        if diffidx > -1:
            return [diffidx, idx]

        nummap[val] = idx

    return []
    
def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([1, 2, 3], 7) == []
    assert two_sum([], 5) == []
    assert two_sum([5], 5) == []
    print("All tests passed.")