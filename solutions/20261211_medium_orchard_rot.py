
from typing import List
from collections import deque

def simulateOrchard(orchard: List[List[str]], days: int) -> List[List[str]]:
    
    dayCount = 0
    rlen, clen = len(orchard), len(orchard[0])
    rottenQ = deque()

    for row in range(rlen):
        for col in range(clen):
            if orchard[row][col] == 'R':
                rottenQ.append((row, col))

    def bfsSpread(row, col):
        for nr, nc in [(row, col+1), (row, col-1), (row+1, col), (row-1, col)]:
            if (
            nr >= 0 and nr < len(orchard) and 
            nc >= 0 and nc < len(orchard[0]) and 
            orchard[nr][nc] == 'T'):
                orchard[nr][nc] = 'R'
                rottenQ.append((nr, nc))

    while rottenQ and dayCount < days:
        for _ in range(len(rottenQ)):  
            row, col = rottenQ.popleft()
            bfsSpread(row, col)
        dayCount +=1

    return orchard

def test_simulateOrchard():
    # Example from the problem
    assert simulateOrchard(
        [["T", "R", "-", "-"],
         ["-", "T", "T", "R"],
         ["T", "T", "-", "R"],
         ["-", "-", "R", "-"]], 2) == [
        ["R", "R", "-", "-"],
        ["-", "R", "R", "R"],
        ["T", "R", "-", "R"],
        ["-", "-", "R", "-"]]

    # Your first grid translated: it takes 4 days for everything to rot
    assert simulateOrchard(
        [["R", "T", "T"],
         ["T", "T", "-"],
         ["-", "T", "T"]], 4) == [
        ["R", "R", "R"],
        ["R", "R", "-"],
        ["-", "R", "R"]]

    # Your second grid translated: the bottom-left tree is cut off and never rots,
    # even after 100 days
    assert simulateOrchard(
        [["R", "T", "T"],
         ["-", "T", "T"],
         ["T", "-", "T"]], 100) == [
        ["R", "R", "R"],
        ["-", "R", "R"],
        ["T", "-", "R"]]

    # Your third grid translated: no healthy trees, so nothing changes
    assert simulateOrchard([["-", "R"]], 3) == [["-", "R"]]

    # NEW: rot moves only one step per day
    assert simulateOrchard([["R", "T", "T", "T"]], 1) == [["R", "R", "T", "T"]]

    # NEW: zero days, so the grid comes back unchanged
    assert simulateOrchard(
        [["T", "T"],
         ["T", "R"]], 0) == [
        ["T", "T"],
        ["T", "R"]]

    print("All tests passed.")