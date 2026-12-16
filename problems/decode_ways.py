# Decode Ways
# Dec 15
# https://leetcode.com/problems/decode-ways/description/


"""
General Idea:
- at each stage we either consume two or consume one
- until we reach a base case of either 2 or 1
- only continue on the 2-path if the 2-digit chunk is valid (<=26)


"""
from functools import cache

@cache
def numDecodings(s) -> int:
    if s[0] == "0":
        return 0

    if len(s) == 1:
        return 1
    
    if len(s) == 2:
        if int(s) > 26:
            return 0 + numDecodings(s[1])
        else:
            return 1 + numDecodings(s[1])


    return numDecodings(s[1:]) + (numDecodings(s[2:]) if int(s[0:2]) <= 26 else 0)

print(numDecodings(input()))