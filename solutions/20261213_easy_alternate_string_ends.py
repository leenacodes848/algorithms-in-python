
def alternateStringEnds(s: str) -> str:
    ptLeft = 0
    ptRight = len(s) -1
    res = []

    while ptLeft < ptRight:
        res.append(s[ptLeft])
        res.append(s[ptRight])
        ptLeft +=1
        ptRight -=1

    if len(s) % 2 != 0:
        res.append(s[ptRight])
    return "".join(res)



# Example 1
# s = "abcde"
# return = "aebdc"
# The characters are taken from indices 0, 4, 1, 3, and 2, producing aebdc.

# Example 2
# s = "abcdef"
# return = "afbecd"
# The characters are taken from indices 0, 5, 1, 4, 2, and 3, producing afbecd.

# Example 3
# s = "x"
# return = "x"
# A one-character string has the same character at the only position, so the result is x.
def test_alternateStringEnds():
    assert alternateStringEnds("abcde") == "aebdc"
    assert alternateStringEnds("abcdef") == "afbecd"
    assert alternateStringEnds("x") == "x"
    print("All tests passed.")