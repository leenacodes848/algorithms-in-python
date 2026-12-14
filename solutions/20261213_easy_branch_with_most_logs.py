
from typing import List
from collections import defaultdict

def branchWithMostFiles(logs: List[str]) -> str:
    dictPushCount = {}
    res = ""
    maxCount = 0

    for logStr in logs:
        action, msg = logStr.split(" ")
        if action == "switch":
            branch = msg
        if action == "push":
            dictPushCount[branch] = dictPushCount.get(branch, 0) +1

    for k, v in dictPushCount.items():
        if v > maxCount:
            maxCount = v
            res = k
    return res


# Example 1
# logs = ["switch main","push a.py","push b.py","switch dev","push c.py","switch main","push d.py"]
# return = "main"
# The main branch receives three pushes and dev receives one, so the result is main.
def test_branchWithMostFiles():
    assert branchWithMostFiles(["switch main","push a.py","push b.py","switch dev","push c.py","switch main","push d.py"]) == "main"
    assert branchWithMostFiles(["switch main","push a.py","switch dev","push b.py","switch main","push c.py"]) == "main"
    assert branchWithMostFiles(["switch main","push a.py","switch dev","push b.py"]) == "main"
    assert branchWithMostFiles(["switch main"]) == ""
    assert branchWithMostFiles([]) == ""
    print("All tests passed.")