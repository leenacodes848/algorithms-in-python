# https://leetcode.com/problems/stock-price-fluctuation/description/
# You are given a stream of records about a particular stock. Each record contains a timestamp and the corresponding price of the stock at that timestamp.

# Unfortunately due to the volatile nature of the stock market, the records do not come in order. Even worse, some records may be incorrect. Another record with the same timestamp may appear later in the stream correcting the price of the previous wrong record.

# Design an algorithm that:

# Updates the price of the stock at a particular timestamp, correcting the price from any previous records at the timestamp.
# Finds the latest price of the stock based on the current records. The latest price is the price at the latest timestamp recorded.
# Finds the maximum price the stock has been based on the current records.
# Finds the minimum price the stock has been based on the current records.
# Implement the StockPrice class:

# StockPrice() Initializes the object with no price records.
# void update(int timestamp, int price) Updates the price of the stock at the given timestamp.
# int current() Returns the latest price of the stock.
# int maximum() Returns the maximum price of the stock.
# int minimum() Returns the minimum price of the stock.
 

# Example 1:

# Input
# ["StockPrice", "update", "update", "current", "maximum", "update", "maximum", "update", "minimum"]
# [[], [1, 10], [2, 5], [], [], [1, 3], [], [4, 2], []]
# Output
# [null, null, null, 5, 10, null, 5, null, 2]

# Explanation
# StockPrice stockPrice = new StockPrice();
# stockPrice.update(1, 10); // Timestamps are [1] with corresponding prices [10].
# stockPrice.update(2, 5);  // Timestamps are [1,2] with corresponding prices [10,5].
# stockPrice.current();     // return 5, the latest timestamp is 2 with the price being 5.
# stockPrice.maximum();     // return 10, the maximum price is 10 at timestamp 1.
# stockPrice.update(1, 3);  // The previous timestamp 1 had the wrong price, so it is updated to 3.
#                           // Timestamps are [1,2] with corresponding prices [3,5].
# stockPrice.maximum();     // return 5, the maximum price is 5 after the correction.
# stockPrice.update(4, 2);  // Timestamps are [1,2,4] with corresponding prices [3,5,2].
# stockPrice.minimum();     // return 2, the minimum price is 2 at timestamp 4.
 

# Constraints:

# 1 <= timestamp, price <= 109
# At most 105 calls will be made in total to update, current, maximum, and minimum.
# current, maximum, and minimum will be called only after update has been called at least once.
import heapq

class StockPrice:

    def __init__(self):
        self.dictTimestampToPrice = {}
        self.maxTime = 0
        self.maxHeap = []
        self.minHeap = []
        

    def update(self, timestamp: int, price: int) -> None:

        self.dictTimestampToPrice[timestamp] = price
        self.maxTime = max(self.maxTime, timestamp)

        heapq.heappush(self.maxHeap, (-price, timestamp))
        heapq.heappush(self.minHeap, (price, timestamp))


    def current(self) -> int:
        return self.dictTimestampToPrice[self.maxTime]

    def maximum(self) -> int:
        currPrice, currTime = heapq.heappop(self.maxHeap)

        while -currPrice != self.dictTimestampToPrice[currTime]:
            currPrice, currTime = heapq.heappop(self.maxHeap)

        heapq.heappush(self.maxHeap, (currPrice, currTime))

        return -currPrice
        

    def minimum(self) -> int:
        currPrice, currTime = heapq.heappop(self.minHeap)

        while currPrice != self.dictTimestampToPrice[currTime]:
            currPrice, currTime = heapq.heappop(self.minHeap)

        heapq.heappush(self.minHeap, (currPrice, currTime))

        return currPrice



def test_stock_price():
    stockPrice = StockPrice()
    stockPrice.update(1, 10)
    stockPrice.update(2, 5)
    assert stockPrice.current() == 5
    assert stockPrice.maximum() == 10
    stockPrice.update(1, 3)
    assert stockPrice.maximum() == 5
    stockPrice.update(4, 2)
    assert stockPrice.minimum() == 2


def test_single_record():
    stockPrice = StockPrice()
    stockPrice.update(5, 100)
    assert stockPrice.current() == 100
    assert stockPrice.maximum() == 100
    assert stockPrice.minimum() == 100


def test_out_of_order_timestamps():
    stockPrice = StockPrice()
    stockPrice.update(3, 30)
    stockPrice.update(1, 10)
    stockPrice.update(2, 20)
    assert stockPrice.current() == 30
    assert stockPrice.maximum() == 30
    assert stockPrice.minimum() == 10


def test_correct_latest_timestamp():
    stockPrice = StockPrice()
    stockPrice.update(1, 10)
    stockPrice.update(2, 20)
    stockPrice.update(2, 5)
    assert stockPrice.current() == 5
    assert stockPrice.maximum() == 10
    assert stockPrice.minimum() == 5


def test_max_corrected_down():
    stockPrice = StockPrice()
    stockPrice.update(1, 100)
    stockPrice.update(2, 50)
    stockPrice.update(1, 1)
    assert stockPrice.maximum() == 50
    assert stockPrice.minimum() == 1
    stockPrice.update(2, 1)
    assert stockPrice.maximum() == 1
    assert stockPrice.minimum() == 1


def test_min_corrected_up():
    stockPrice = StockPrice()
    stockPrice.update(1, 1)
    stockPrice.update(2, 50)
    stockPrice.update(1, 100)
    assert stockPrice.minimum() == 50
    assert stockPrice.maximum() == 100
    assert stockPrice.current() == 50


def test_duplicate_prices():
    stockPrice = StockPrice()
    stockPrice.update(1, 5)
    stockPrice.update(2, 5)
    stockPrice.update(1, 10)
    assert stockPrice.minimum() == 5
    assert stockPrice.maximum() == 10
    stockPrice.update(2, 10)
    assert stockPrice.minimum() == 10
    assert stockPrice.maximum() == 10


def test_same_price_reupdate():
    stockPrice = StockPrice()
    stockPrice.update(1, 7)
    stockPrice.update(1, 7)
    assert stockPrice.current() == 7
    assert stockPrice.maximum() == 7
    assert stockPrice.minimum() == 7
    stockPrice.update(2, 3)
    assert stockPrice.minimum() == 3
    stockPrice.update(2, 7)
    assert stockPrice.minimum() == 7
    assert stockPrice.maximum() == 7


def test_many_corrections_same_timestamp():
    stockPrice = StockPrice()
    stockPrice.update(1, 10)
    stockPrice.update(1, 20)
    stockPrice.update(1, 5)
    stockPrice.update(1, 15)
    assert stockPrice.current() == 15
    assert stockPrice.maximum() == 15
    assert stockPrice.minimum() == 15


def test_large_values():
    stockPrice = StockPrice()
    stockPrice.update(1000000000, 1000000000)
    stockPrice.update(1, 1)
    assert stockPrice.current() == 1000000000
    assert stockPrice.maximum() == 1000000000
    assert stockPrice.minimum() == 1


def test_interleaved_updates_and_queries():
    stockPrice = StockPrice()
    stockPrice.update(10, 40)
    stockPrice.update(5, 60)
    assert stockPrice.maximum() == 60
    stockPrice.update(5, 20)
    assert stockPrice.maximum() == 40
    assert stockPrice.minimum() == 20
    stockPrice.update(10, 10)
    assert stockPrice.minimum() == 10
    assert stockPrice.current() == 10
    stockPrice.update(7, 90)
    assert stockPrice.maximum() == 90
    assert stockPrice.current() == 10
    stockPrice.update(7, 15)
    assert stockPrice.maximum() == 20
    assert stockPrice.minimum() == 10