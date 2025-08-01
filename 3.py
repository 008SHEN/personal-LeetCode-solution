# 🔍 Sliding Window Format (Used in LeetCode 3: Longest Substring Without Repeating Characters)
# ✨ Given:
# S = "abcabcbb" (a string)

# 🪟 Sliding Window Concept:
# We want to find the longest substring without repeating characters.

# 🔧 Variables:
# L = Left pointer of the window

# R = Right pointer of the window

# W = (R - L) + 1 → current window size

# Set = stores unique characters in the window

# 🧠 Core Idea:
# Use a set to store unique characters while moving the R pointer.
# If you see a duplicate character, shrink the window from the left (move L) until the duplicate is removed.
# s= abcabcbd
#    L R 
# W= (R-L_)+1
# this can find the length 
# becuse r and l start at 0 so 0-0+1 so length is 1 
# ✅滑动窗口：
# 用于子字符串/子数组。

# 保留一个窗口（一个范围）并移动它以找到有效的结果。

# 例如：“查找最长的不重复子字符串。”

# ✅两个指针：
# 用于比较两侧或两个位置的值。

# 没有窗口 — 只有两个索引一起工作。

# 例如：“找到两个相加等于目标的数字。”
# 滑动窗口= 扩大/缩小范围。

# 两个指针= 两个索引移动以查找某些东西。
# A subarray is a contiguous (continuous) portion of the original array.

# which mean subarry you cant not change the element postaiton 
# like nums=[1,2,3,4]
# you cant change it to like nums.sort()
# like 4 3 21 
# if you change it the postation itis error 
# ay = contiguous, and subset = any elements regardless of position.
class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        seen = set()
        left = 0
        max_len = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            max_len = max(max_len, right - left + 1)

        return max_len

             

# left is the start of the current substring (window).

# When we find a duplicate, we move left forward to shrink the window.

# This keeps the substring valid (no repeats).