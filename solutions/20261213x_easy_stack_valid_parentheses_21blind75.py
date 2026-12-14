# https://leetcode.com/problems/valid-parentheses/

# Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.
# An input string is valid if:
# Open brackets must be closed by the same type of brackets.
# Open brackets must be closed in the correct order.
# Every close bracket has a corresponding open bracket of the same type.
 

# Example 1:
# Input: s = "()"
# Output: true

# Example 2:
# Input: s = "()[]{}"
# Output: true

# Example 3:
# Input: s = "(]"
# Output: false

# Example 4:
# Input: s = "([])"
# Output: true
# Example 5:
# Input: s = "([)]"
# Output: false

# Constraints:

# 1 <= s.length <= 104
# s consists of parentheses only '()[]{}'.
def isValid(s: str) -> bool:

    # brack_stack = []
    # for v in s:
    #     if v in "({[":
    #         brack_stack.append(v)
    #     elif v in ")}]":
    #         if len(brack_stack) <= 0:
    #             return False

    #         openchar = brack_stack.pop()
    #         if v == ")" and openchar != "(":
    #             return False
    #         if v == "}" and openchar != "{":
    #             return False
    #         if v == "]" and openchar !="[":
    #             return False

    # return len(brack_stack) == 0

    mystack = []
    # for loop each character in the string
    # add each char if it's an open paren
    # if it's not an open paren, then the paren is invalid
    for eachstring in s:
        if eachstring in "{[(":
            mystack.append(eachstring)
        else:
            if len(mystack) <= 0:
                return False

            # if we get to a closing paren we check validity
            # we do this by popping the previous open paren off the stack
            openparen = mystack.pop()
            if eachstring == ")" and openparen != "(":
                return False
            if eachstring == "]" and openparen != "[":
                return False
            if eachstring == "}" and openparen != "{":
                return False

    # check that the stack is empty at the end
    # if it's empty the parentheses is valid
    return len(mystack) == 0

    

def test_isValid():
    assert isValid("()") == True
    assert isValid("()[]{}") == True
    assert isValid("(]") == False
    assert isValid("([])") == True
    assert isValid("([)]") == False
    assert isValid("{[]}") == True
    assert isValid("{[}]") == False
    assert isValid("") == True
    assert isValid("(") == False
    assert isValid(")") == False

    print("All tests passed.")