# https://leetcode.com/problems/3sum/submissions/2203566781/
# Goal: find all unique triplets in an array that sum to 0

# Ideas:
"""
Naively:

1. Sort
2. Fix an index. O(n)
3. Then do two sum for the complement in the following array O(n)
== O(nlogn + n^2)

Two sum: O(n)
- for each number you see, first check your hashmap for your value. If there you get the twosum
- Else: set a hashmap with the complement as a key, index as value
"""


triplets = set()

# 1. sort
array = [int(x) for x in input().split()]
array.sort()

# 2. loop through
for outer_idx, outer in enumerate(array):
    seen = dict()
    prev = None
    for inner in array[outer_idx + 1:]:
        if inner == prev:
            continue
        if inner in seen:
            triplets.add((outer, seen[inner], inner))

        seen[-(inner + outer)] = inner

        prev = inner


print(*set(triplets))




