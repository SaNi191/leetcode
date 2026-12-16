# Jump Game
# Dec 11
# https://leetcode.com/problems/jump-game/


""" 
Idea:
- we want to avoid repeating work. Caching idea: a function that defines whether an index can reach the final result.
- begin with the furthest point: saves the most work (as we move closer we know the result already for the last run)

1. Begin at start index
2. Feed to can_reach_end(start_index)
3. can_reach_end(index):
    first check if index + nums[index] >= len(nums) - 1 (index of last element)
        return true
    else:
        iterate can_reach_end(index + cur) from cur = nums[index] to cur = 1
        if any True, return True; else continue

    return False

Most important: to avoid repeated work we need to memoize answers
"""
from functools import cache


nums = [1, 3, 1, 5, 1, 0, 1, 2, 0, 5, 2, 1, 0]

end_index = len(nums) - 1
max_reached = 0

@cache
def can_reach_end(index):
    max_reach = nums[index] + index

    global max_reached
    if max_reached >= max_reach:
        return False

    max_reached = max(max_reach, max_reached)
    
    if max_reach >= end_index:
        return True

    for i in range(nums[index]):
        cur = max_reach - i
        if can_reach_end(cur):
            return True

    return False

print(can_reach_end(0))


# Post-mortem:
# We actually had a lot more work that could be saved in this memoization algorithm
# Firstly, by adding the max_reached, we can directly check if we are able to exceed that range with the current index
# This eliminates extra work often

# Key issue though: even though we save the work using caching for checks, the checks still happen every time!
# IE. we can still call can_reach_end(3) multiple times in a run even if it returns immediately using a cache (that still costs!)
# Instead: using a greedy algorithm, we can just iterate through once while tracking the max reachable!
# This is O(n) instead of O(n^2)!

# Good takeaway: after implementing memoization make to also consider how much each state does. 
# In this case, we still have an O(n) loop through cur