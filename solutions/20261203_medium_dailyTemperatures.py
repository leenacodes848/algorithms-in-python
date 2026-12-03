# https://leetcode.com/problems/daily-temperatures/

# Given an array of integers temperatures represents the daily temperatures, return an array answer such that answer[i] is the number of days you have to wait after the ith day to get a warmer temperature. If there is no future day for which this is possible, keep answer[i] == 0 instead.
# Example 1:
# Input: temperatures = [73,74,75,71,69,72,76,73]
# Output: [1,1,4,2,1,1,0,0]

# Example 2:
# Input: temperatures = [30,40,50,60]
# Output: [1,1,1,0]

# Example 3:
# Input: temperatures = [30,60,90]
# Output: [1,1,0]
 
# Constraints:
# 1 <= temperatures.length <= 105
# 30 <= temperatures[i] <= 100

def dailyTemperatures(temperatures: list[int]) -> list[int]:
    # solution 1
    # use a stack to keep track of temperature at each index to optimize runtime
    listRes = [0] * len(temperatures)
    stackTemps = []
    
    for idx in range(len(temperatures)):
        intCurrTemp = temperatures[idx]
        while stackTemps and intCurrTemp > temperatures[stackTemps[-1]]:
            intPrevIdx = stackTemps.pop()
            listRes[intPrevIdx] = idx - intPrevIdx 

        stackTemps.append(idx)

    return listRes

def test_dailyTemperatures():
    assert dailyTemperatures([73,74,75,71,69,72,76,73]) == [1,1,4,2,1,1,0,0]
    assert dailyTemperatures([30,40,50,60]) == [1,1,1,0]
    assert dailyTemperatures([30,60,90]) == [1,1,0]
    print("All tests passed.")
