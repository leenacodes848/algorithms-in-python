def reverseString(s: str) -> str:
    arrStr = list(s)

    ptLeft = 0
    ptRight = len(s)-1

    while ptLeft < ptRight:
        arrStr[ptLeft], arrStr[ptRight] = arrStr[ptRight], arrStr[ptLeft]
        ptLeft +=1
        ptRight -=1

    return "".join(arrStr)



# Example 1
# s = "capital"
# return = "latipac"
# Read capital from the last letter to the first: l, a, t, i, p, a, c.

# Example 2
# s = "Pay $25, now!"
# return = "!won ,52$ yaP"
# Spaces, digits and punctuation are reversed just like letters. The last character ! comes first and the first character P comes last.

# Example 3
# s = " a"
# return = "a "
# The leading space is a character too, so it ends up at the end.

# Constraints
# 1 <= s.length <= 5000
# s contains only printable ASCII characters (character codes 32 to 126), including spaces.
def test_checkInTimes():
    assert reverseString("capital") == "latipac"
    assert reverseString("Pay $25, now!") == "!won ,52$ yaP"
    assert reverseString(" a") == "a "
    assert reverseString("z") == "z"