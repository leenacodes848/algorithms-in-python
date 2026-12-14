
from typing import List
def earnTheMost(prices: List[int], approach: List[int], mrK: int) -> int:
    # # solution 1 (brute force)
    # maxSum = float('-inf')
    # for idx in range(len(prices)):
    #     maxSum += prices[idx] * approach[idx]

    # half = mrK // 2
    # for i in range(0, len(prices) - mrK + 1):
    #     newSum = 0
    #     actions = approach[:]
    #     for j in range(i, i + mrK):
    #         actions[j] = 0 if j < i + half else 1

    #     for s in range(len(approach)):
    #         newSum += prices[s] * actions[s]

    #     maxSum = max(newSum, maxSum)

    # return maxSum

    # # solution 2
    # arrLen = len(prices)
    # half = mrK // 2
    # pre_sum = [0] * (arrLen + 1)
    # pre_price = [0] * (arrLen + 1)

    # for i in range(arrLen):
    #     pre_sum[i + 1] = prices[i] * approach[i] + pre_sum[i]
    #     pre_price[i + 1] = pre_price[i] + prices[i]

    # maxPrice = pre_sum[arrLen]
    # best = float('-inf')

    # for idx in range(arrLen - mrK + 1):
    #     pointer = idx + mrK
    #     old = pre_sum[pointer] - pre_sum[idx]
    #     nxt = pre_price[pointer] - pre_price[idx + half]
    #     best = max(best, maxPrice - old + nxt)

    # return best

    # # solution 3
    # res = float('-inf')
    # half = mrK //2
    # for idx in range(len(prices)):
    #     res += prices[idx] * approach[idx]
    
    # currSum = 0
    # for i in range (0, len(approach) - mrK + 1):
    #     for j in range(len(approach)):
    #         if j >= i and j < i + half:
    #             currSum += 0
    #         elif j >= i + half and j < i + mrK:
    #             currSum += prices[j]
    #         else:
    #             currSum += prices[j] * approach[j]
    #     if currSum > res:
    #         res = currSum
    #     currSum = 0
    # return res

    # solution 4
    res = float('-inf')
    half = mrK // 2
    numDays = len(prices)
    prefixSum = [0] * (numDays + 1)
    prefixPrices = [0] * (numDays + 1)

    for idx in range(len(prices)):
        prefixSum[idx + 1] = prices[idx] * approach[idx] + prefixSum[idx]
        prefixPrices[idx + 1] = prices[idx] + prefixPrices[idx]

    currVal = prefixSum[numDays]

    for day in range(0, numDays - mrK + 1):
        pt = day + mrK
        holdPrice = prefixSum[pt] - prefixSum[day]
        sellPrice = prefixPrices[pt] - prefixPrices[day + half]
        res = max(res, currVal - holdPrice + sellPrice)

    return res




def test_earnTheMost_example_1():
    prices = [2, 4, 1, 5, 10, 6]
    approach = [-1, 1, 0, 1, -1, 0]
    mrK = 4
    assert earnTheMost(prices, approach, mrK) == 18

def test_earnTheMost_given_example():
    assert earnTheMost([2, 4, 1, 5, 10, 6], [-1, 1, 0, 1, -1, 0], 4) == 18


def test_earnTheMost_window_is_whole_array():
    # Only one window: [hold, sell] -> 0 + 7
    assert earnTheMost([3, 7], [-1, -1], 2) == 7


def test_earnTheMost_already_all_sells_rewrite_can_hurt():
    # Must pick a window, so we lose one sell; lose the cheapest (price 1)
    assert earnTheMost([1, 2, 3, 4], [1, 1, 1, 1], 2) == 9


def test_earnTheMost_all_buys_negative_answer():
    # base = -12; best window is indices 2..3 -> [-5, -1, 0, 5] = -1
    assert earnTheMost([5, 1, 1, 5], [-1, -1, -1, -1], 2) == -1


def test_earnTheMost_all_holds():
    # Best is to sell the single most expensive day reachable as a second half
    assert earnTheMost([4, 8, 2, 6], [0, 0, 0, 0], 2) == 8


def test_earnTheMost_window_at_start():
    # Window 0..3 turns the two big buys into holds and sells 1 + 1
    assert earnTheMost([100, 100, 1, 1, 1], [-1, -1, 0, 0, 1], 4) == 3