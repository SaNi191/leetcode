# Kth Largest Element
# https://leetcode.com/problems/kth-largest-element-in-an-array/

# Dec 13



"""
Idea:
I believe this is the selectin problem.

Solve via pivots for a runtime of O(n)

Random pivot to partition: count how many are less
- if k - 1 are less then you have the kth element
- if less than k-1 are less, then choose pivot out of the right
- otherwise, pick pivot from left

Note: because there can be duplicates, we want to also count the number of same

"""
from random import randint
def partition(pos, array):
    pivot = array[pos]
    left = []
    equal = []
    right = []

    for val in array:
        if val > pivot:
            right.append(val)

        elif val < pivot:
            left.append(val)

        else:
            equal.append(val)

    return left, equal, right


nums = [3,2,1,5,6,4]
k = len(nums) - 2 + 1
cur = nums
ans = 0
seen = 0

while True:
    left, equal, right = partition(randint(0, len(cur) - 1), cur)

    if seen + len(left) >= k:
        cur = left
    elif seen + len(left) + len(equal) >= k:
        ans =  equal[0]
        break
    else:
        seen += len(left) + len(equal)
        cur = right
print(ans)


"""
Overall good!

Be careful about reading the question! It was kth largest, not kth element
Tracking the equal let us only keep one partition, which was good
What I hadn't considered before writing was the seen aspect.
We need to track the number of seen previously that are no longer in the considerable set or we lose important information.
"""