    
from typing import List 
def sortAdjacentPairs(values: List[int]) -> List[int]:

    res = values[:]

    for idx in range(1, len(res), 2):
        if res[idx] < res[idx-1]:
            res[idx], res[idx-1] = res[idx-1], res[idx]

    return res


# Example 1
# values = [5,4,2,3,7]
# return = [4,5,2,3,7]
# The pair [5,4] becomes [4,5], [2,3] is already sorted, and the final 7 is unpaired.

# Example 2
# values = [3,1,4,2]
# return = [1,3,2,4]
# Sort the two independent pairs [3,1] and [4,2]. 

def test_sortAdjacentPairs():
    assert sortAdjacentPairs([5,4,2,3,7]) == [4,5,2,3,7]
    assert sortAdjacentPairs([3,1,4,2]) == [1,3,2,4]
    assert sortAdjacentPairs([1]) == [1]
    assert sortAdjacentPairs([]) == []
    print("All tests passed.")
    