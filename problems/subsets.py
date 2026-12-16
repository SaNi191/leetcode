# Subsets
# https://leetcode.com/problems/subsets/description/


# Dec 8

"""
Idea:
1. Begin with empty set
2. For every element in the array, append itself to every element in the power set, then append that modified subset to the power set
"""


nums = [1, 2, 3]
power_set = [[]]


for i in nums:
    for ind in range(len(power_set)):
        # do this way instead of a for each so that we do not start iterating on elements we just added
        power_set.append(power_set[ind] + [i])
print(power_set)