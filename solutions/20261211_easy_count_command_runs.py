
from typing import List
def countCommandRuns(commands: List[str]) -> List[int]:

    # # solution 1
    # dictCommand = {}
    # dictCommand['cp'] = 0
    # dictCommand['ls'] = 0
    # dictCommand['mv'] = 0

    # for idx in range(len(commands)):
    #     val = commands[idx]
    #     if val == 'cp' or val == 'ls' or val == 'mv':
    #         dictCommand[val] = dictCommand.get(val, 0) + 1
    #     else:

    #         idxStr = val[1:]
    #         idxInt = int(idxStr)
    #         preVal = commands[idxInt-1]
    #         commands[idx] = preVal
    #         dictCommand[preVal] = dictCommand.get(preVal, 0) +1
            
    # return [v for k, v in dictCommand.items()]

    # solution 2
    dictCounts = {}
    dictCounts['cp'] = 0
    dictCounts['ls'] = 0
    dictCounts['mv'] = 0

    mappedCmd = []
    for cmd in commands:
        if cmd[0] == '!':
            idx = int(cmd[1:])
            cmd = mappedCmd[idx - 1]
        
        mappedCmd.append(cmd)
        dictCounts[cmd] += 1

    return [dictCounts['cp'], dictCounts['ls'], dictCounts['mv'],]
    

def test_countCommandRuns():
    # --- Examples from the problem ---
    assert countCommandRuns(["ls", "cp", "mv", "!3", "mv", "!1", "!6"]) == [1, 3, 3]
    assert countCommandRuns(["cp", "!1", "!2", "!3", "ls"]) == [4, 1, 0]
    assert countCommandRuns(["mv", "!1", "ls", "!2", "!4", "!3"]) == [0, 2, 4]

    # --- Small edge cases ---
    assert countCommandRuns(["ls"]) == [0, 1, 0]           # single command
    assert countCommandRuns(["cp", "ls", "mv"]) == [1, 1, 1]  # no repeats at all
    assert countCommandRuns(["mv", "mv", "mv"]) == [0, 0, 3]  # output order is still [cp, ls, mv]
    assert countCommandRuns(["cp", "!1"]) == [2, 0, 0]     # smallest possible repeat

    # --- Two-digit positions (don't just read one character after "!") ---
    assert countCommandRuns(["ls", "cp", "mv", "ls", "cp", "mv", "ls", "cp", "mv", "mv", "!10", "!11"]) == [3, 3, 6]

    # --- Chains that cross each other ---
    assert countCommandRuns(["cp", "ls", "!2", "!1", "!3", "!4", "!5", "!6"]) == [4, 4, 0]
    assert countCommandRuns(["mv", "ls", "cp", "!3", "!2", "!1", "!4", "!5", "!6"]) == [3, 3, 3]

    # --- Large inputs (1000 commands) ---
    # Each entry repeats the one right before it, so chains get up to 999 links long
    assert countCommandRuns(["ls"] + ["!%d" % i for i in range(1, 1000)]) == [0, 1000, 0]
    # Every repeat points at position 1
    assert countCommandRuns(["cp"] + ["!1"] * 999) == [1000, 0, 0]
    # Three-digit position: position 999 is "mv"
    assert countCommandRuns((["cp", "ls", "mv"] * 333) + ["!999"]) == [333, 333, 334]
    # A long chain, then a plain command, then repeats of it
    assert countCommandRuns(["mv"] + ["!%d" % i for i in range(1, 100)] + ["ls"] + ["!101"] * 10) == [0, 11, 100]

    print("All tests passed!")