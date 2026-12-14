
from typing import List
from collections import Counter
from collections import defaultdict
def brightestPosition(lights: List[List[int]]) -> int:
    # # solution 1
    # counterLightSpot = Counter()
    # for lamp in lights:
    #     position, radius = lamp
    #     for i in range(position-radius, position+radius+1):
    #         counterLightSpot[i] +=1
    # # maxBrightness = max(counterLightSpot.values())
    # # return min(pos for pos, count in counterLightSpot.items() if count == maxBrightness)
    # return min(counterLightSpot.items(), key=lambda x: (-x[1], x[0]))[0]
    
    # # solution 2
    # res = None
    # dictChange = defaultdict(int)
    # for position, radius in lights:
    #     dictChange[position - radius] +=1
    #     dictChange[position + radius + 1] -=1

    # brightness = 0
    # maxBrightness = 0
    # for coord in sorted(dictChange):
    #     brightness += dictChange[coord]
    #     if brightness > maxBrightness:   
    #         maxBrightness = brightness
    #         res = coord
    
    # return res

    # solution 3
    dictBright = Counter()

    for position, radius in lights:
        dictBright[position - radius] +=1
        dictBright[position + radius +1] -=1
    
    maxPosition = None
    maxBright = 0
    bright = 0
    for idx in sorted(dictBright):
        bright += dictBright[idx]
        if maxPosition == None or bright > maxBright:
            maxBright = bright
            maxPosition = idx

    return maxPosition

    




def test_brightest_position():
    assert brightestPosition([[-3, 2], [1, 2], [3, 3]]) == -1
    assert brightestPosition([[1, 0], [0, 1]]) == 1

    # Extra edge cases
    assert brightestPosition([[5, 0]]) == 5                    # single light, radius 0
    assert brightestPosition([[0, 1]]) == -1                   # single light, answer is left edge
    assert brightestPosition([[0, 1], [2, 1]]) == 1            # intervals touch at one point (inclusive)
    assert brightestPosition([[0, 5], [0, 5]]) == -5           # identical lights
    assert brightestPosition([[10, 1], [0, 1]]) == -1          # no overlap, pick smallest coordinate
    assert brightestPosition([[-100000000, 100000000], [100000000, 100000000]]) == 0  # extreme values

    print("All tests passed!")