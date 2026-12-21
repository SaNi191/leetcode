# Find All Anagrams in a String
# https://leetcode.com/problems/find-all-anagrams-in-a-string/description/
# Dec 17

"""
The idea is fairly straightforward:
1. Track the current set of letters using a 26-element list (mutable) for both the pattern (p) and a len(p) size window on s
2. To avoid recomputing this set of letters every turn we add the computed latest element and remove the first once done each turn

This should result in an O(n) solution with a constant 26-element comparison per loop

"""
class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        ans = []

        def alpha_pos(letter):
            return ord(letter) - ord('a')
        
        # the 26-"tuple" strikes again
        p_count = [0] * 26
        for letter in p:
            p_count[alpha_pos(letter)] += 1
        
        total = len(s)
        size = len(p)
        start = -size + 1

        # we want to hold the current in another 26-"tuple" for comparison
        cur_count = [0] * 26

        while start + size <= total:
            cur_count[alpha_pos(s[start + size - 1])] += 1
            if start < 0:
                start+=1
                continue

            if cur_count == p_count:
                ans.append(start)
            
            cur_count[alpha_pos(s[start])] -= 1
            start+=1

        return ans

if __name__ == "__main__":
    s = Solution()
    print(s.findAnagrams("cbaebabacd", "abc"))
