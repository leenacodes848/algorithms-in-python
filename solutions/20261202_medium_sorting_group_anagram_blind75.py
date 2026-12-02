# https://leetcode.com/problems/group-anagrams/

# Given an array of strings strs, group the anagrams together. You can return the answer in any order.

# Example 1:

# Input: strs = ["eat","tea","tan","ate","nat","bat"]
# Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

# Explanation:

# There is no string in strs that can be rearranged to form "bat".
# The strings "nat" and "tan" are anagrams as they can be rearranged to form each other.
# The strings "ate", "eat", and "tea" are anagrams as they can be rearranged to form each other.
# Example 2:

# Input: strs = [""]

# Output: [[""]]

# Example 3:

# Input: strs = ["a"]

# Output: [["a"]]

 

# Constraints:

# 1 <= strs.length <= 104
# 0 <= strs[i].length <= 100
# strs[i] consists of lowercase English letters.

from collections import defaultdict

def groupAnagrams(strs: list[str]) -> list[list[str]]:
    
    # solution 1
    # anagram_map = defaultdict(list)
    # for val in strs:
    #     val_key = "".join(sorted(val))
    #     anagram_map[val_key].append(val)

    # return [val for val in anagram_map.values()]

    # solution 2
    # create a dicitonary that pairs keys with lists
    amap = defaultdict(list)
    # for loop over each word in the string array
    for eachword in strs:
        # sort each word and recreate as a string as a sorted key
        # append the original string to a list associated with key 
        amap[("".join(sorted(eachword)))].append(eachword)
    
    # return the arrays for each key
    return [val for val in amap.values()]

    # return []



def test_groupAnagrams():
    assert groupAnagrams(["eat","tea","tan","ate","nat","bat"]) == [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
    assert groupAnagrams([""]) == [[""]]
    assert groupAnagrams(["a"]) == [["a"]]
    print("All tests passed.")