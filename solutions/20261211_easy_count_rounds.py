
from typing import List

def countRounds(deck1: List[int], deck2: List[int]) -> int:
    # # solution 1
    # res = 0

    # ptOne = 0
    # ptTwo = 0

    # while ptOne < len(deck1) and ptTwo < len(deck2):

    #     cardOne = deck1[ptOne]
    #     cardTwo = deck2[ptTwo]

    #     if cardOne >= cardTwo:
    #         deck1.append(cardOne)
    #         deck1.append(cardTwo)
    #     else:
    #         deck2.append(cardTwo)
    #         deck2.append(cardOne)

    #     ptOne +=1
    #     ptTwo +=1
    #     res +=1

    # return res

    resRounds = 0
    pt1, pt2 = 0, 0
    while pt1 < len(deck1) and pt2 < len(deck2):

        c1, c2 = deck1[pt1], deck2[pt2]
        if c1 >= c2:
            deck1.append(c1)
            deck1.append(c2)
        else:
            deck2.append(c2)
            deck2.append(c1)
        
        pt1 +=1
        pt2 +=1
        resRounds +=1

    return resRounds


def test_countRounds():
    # The 3 examples from the problem
    assert countRounds([1, 2], [3, 2, 4]) == 4
    assert countRounds([3, 7], [3, 2]) == 2          # tie goes to deck 1
    assert countRounds([2, 1, 3], [5, 4]) == 3

    # One card each: the game ends in round 1
    assert countRounds([5], [3]) == 1                 # deck 1 wins
    assert countRounds([4], [4]) == 1                 # tie -> deck 1 wins
    assert countRounds([3], [5]) == 1                 # deck 2 wins
    assert countRounds([1], [13]) == 1                # min vs max card value

    # Ties
    assert countRounds([5, 5], [5, 5]) == 2           # all ties
    assert countRounds([7, 7, 1], [7, 2]) == 2        # tie first, then a normal win

    # One side always wins
    assert countRounds([13, 13, 13], [1, 1]) == 2     # deck 1 dominates
    assert countRounds([1, 1], [13, 13, 13]) == 2     # deck 2 dominates
    assert countRounds([13], [1, 1, 1, 1, 1]) == 5    # very different sizes

    # Max length (1000 cards each)
    assert countRounds([13] * 1000, [1] * 1000) == 1000
    assert countRounds([1] * 1000, [13] * 1000) == 1000

    # Long random game (12,212 rounds) to check speed
    # rng = random.Random(844)
    # n = rng.randint(200, 1000)
    # m = rng.randint(200, 1000)
    # deck1 = [rng.randint(1, 13) for _ in range(n)]
    # deck2 = [rng.randint(1, 13) for _ in range(m)]
    # assert countRounds(deck1, deck2) == 12212

    print("all tests passed")
