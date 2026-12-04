# https://leetcode.com/problems/longest-substring-without-repeating-characters/
# all tests passed
def lengthOfLongestSubstring(s: str) -> int:
        # solution 1
        # string once and exclude them on the left as we see duplicates
        # time is O(n), space is O(n) to keep track of seen chars
        intRes = 0
        setCurrSubStr = set()

        intLeftPointer = 0
        intRightPointer = 0
        # use a sliding window to exclude duplicates on
        # the left as we move the right pointer forward
        while intRightPointer < len(s):
            while s[intRightPointer] in setCurrSubStr:
                # as long as we see value at idx right we keep
                # removing left values until we have removed
                # the duplicate
                setCurrSubStr.remove(s[intLeftPointer])
                intLeftPointer+=1

        
            # check if this non-duplicate string is
            # longer than the longest string
            intRes = max(intRes, intRightPointer-intLeftPointer + 1)
                # then add the right value once there isn't
            # a duplicate on the left
            setCurrSubStr.add(s[intRightPointer])
            intRightPointer +=1
                

        return intRes

def test_lengthOfLongestSubstring():
    assert lengthOfLongestSubstring("abcabcbb") == 3
    assert lengthOfLongestSubstring("bbbbb") == 1
    assert lengthOfLongestSubstring("pwwkew") == 3
    assert lengthOfLongestSubstring("") == 0
    assert lengthOfLongestSubstring(" ") == 1
    assert lengthOfLongestSubstring("au") == 2
    assert lengthOfLongestSubstring("dvdf") == 3
    print("All tests passed.")