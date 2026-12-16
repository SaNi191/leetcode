# Maximum Subarray 
# https://leetcode.com/problems/maximum-subarray/description/


# Dec 10

"""
WE KNOW this:
- growing window. Grow rightwards continually until we get a negative sum
- Once negative, we continue from the left of the next and record the old total + subarray, whenever we start anew store the max of the encountered
- Core idea: if a subarray is ever negative it cant be part of the solution.
"""

nums = [int(i) for i in input().split()] # [3, 31, 1, -12, 5 , -1, 81, -45, -100, 102, -52, 21, 4, 1, 2, 4, -5, 10, 2, 0, 81]

# -2,1,-3,4,-1,2,1,-5,4
cum = 0
cur = 0

best = nums[0]

while cur < len(nums):
    cum += nums[cur]
    best = max(cum, best)

    if cum < 0:
        cum = 0

    cur += 1

print(best)
    