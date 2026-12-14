# https://leetcode.com/problems/longest-common-prefix/description/
# Write a function to find the longest common prefix string amongst an array of strings.
# If there is no common prefix, return an empty string "".

# Example 1:
# Input: strs = ["flower","flow","flight"]
# Output: "fl"
# Example 2:
# Input: strs = ["dog","racecar","car"]
# Output: ""
# Explanation: There is no common prefix among the input strings.
 
# Constraints:
# 1 <= strs.length <= 200
# 0 <= strs[i].length <= 200
# strs[i] consists of only lowercase English letters if it is non-empty.


def longestCommonPrefix(strs: list[str]) -> str:

    # # solution 1
    # # initialize empty string
    # res = "" 
    # # for loop through the length of the first string, and check if each character is present in all other strings at the same index
    # for idx in range(len(strs[0])):
    #     # for loop through each string in the list
    #     for eachword in strs:
    #         # if the index is out of range for the current string or the character at the current index does not match the character in the first string, return the result
    #         if idx == len(eachword) or eachword[idx] != strs[0][idx]:
    #             return res
    #     # add the character at the current index to the result string
    #     res += strs[0][idx]

    # return res

    # solution 2
    strRes = ""
    strFirstWord = strs[0]

    for idx in range(len(strFirstWord)):
        for word in strs:
            if idx == len(word) or word[idx] != strFirstWord[idx]:
                return strRes
        strRes += word[idx]

    return strRes

def test_longestCommonPrefix():
    assert longestCommonPrefix(["flower","flow","flight"]) == "fl"
    assert longestCommonPrefix(["dog","racecar","car"]) == ""
    assert longestCommonPrefix([""]) == ""
    assert longestCommonPrefix(["a"]) == "a"
    assert longestCommonPrefix(["ab", "a"]) == "a"

    print("All tests passed.")
