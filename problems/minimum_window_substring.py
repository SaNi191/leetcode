# Minimum Window Substring - Hard
# https://leetcode.com/problems/minimum-window-substring/description/
# Dec 18


"""
Idea: window that only shrinks, and shifts such that we know there is no smaller solution on the left
1. This smallest window substring of s must begin and end with an character present within t
- aside: considered extracting out with only letters in t first
-  but this is only useful if the set of unique chars in t is < set of unique chars in s
2. Have a left and right pointer. First iteration: grow right pointer until we satisfy condition with window [left, right]
3. We know there is a valid substring in this [left, right interval] and know that *right is essential, 
    so we shrink left until it is no longer valid. Remember the last valid window before the shrink as ans
4. Then shift the shrunken window rightwards until we satisfy the condition again. 
5. Repeat 3-4 until right - left = len(t) - 1 or right = len(s), then return s[ans_left:ans_right]

Worst case O(n*m), no backtracking thankfully.
- potential (skippable?) TODO small optimizations: only do validity checks when growing right if the right pointer is at an element of t 
- similarly: only do validity checks when shrinking if left pointer was previously pointed at an element of t.
- do this to avoid repeated O(m) comparisons

Post-mortem fix:
- change how we were storing/checking validity. Instead of checking all values each time, we only care about the bounds!
- the new way of adding an integer satisfied and doing one check at add/remove allows us to avoid the O(m) comparison altogether
"""

import string

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        char_to_idx = {ch:i for i, ch in enumerate(string.ascii_letters)}

        t_set = set(t)
        t_counts = [0]*52

        for letter in t:
            t_counts[char_to_idx[letter]] += 1

        def is_valid(counts):
            return all(counts[char_to_idx[ch]] >= t_counts[char_to_idx[ch]] for ch in t_set)

        cur_counts = [0] * 52

        left = 0
        right = 0

        ans_left = -1
        ans_right = -1

        shrink = False
        satisfied = 0
        while right < len(s):
            right_char = s[right]
            left_char = s[left]

            if not shrink: 
                right_idx = char_to_idx[right_char]
                cur_counts[right_idx] += 1

                if cur_counts[right_idx] <= t_counts[right_idx]:
                    satisfied += 1
            
            if satisfied == len(t):
                ans_left = left
                ans_right = right

                # found min possible size
                if ans_right - ans_left == len(t) - 1:
                    break

                shrink = True
            elif ans_left != -1:
                shrink = False
                right += 1
            else:
                # grow mode: should only occur in first round before any shrinking
                assert shrink == False
                right += 1
                continue
            left_idx = char_to_idx[left_char] 
            cur_counts[left_idx] -= 1
            if cur_counts[left_idx] < t_counts[left_idx]:
                satisfied -= 1

            left += 1


        return s[ans_left:ans_right + 1] if ans_left >= 0 and ans_right >= 0 else ""
    
if __name__ == "__main__":
    s = Solution()

    print(s.minWindow("ADOBECODEBANC", "ABC"))
    print(s.minWindow("a", "a"))
    print(s.minWindow("a", "aa"))
    print(s.minWindow("aaflslflsldkalskaaa", "aaa"))
    
