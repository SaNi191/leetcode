# Search in Rotated Sorted Array
# https://leetcode.com/problems/search-in-rotated-sorted-array/


# Dec 7

"""
General Idea:

We want to find the original first using binary search.


Check mid: 
- check if num[mid - 1] > num[mid], if yes, then return mid.
- if left > mid: mid was originally in front of left, so search for start with new bounds [left + 1, mid]
    - we know left is not start because left > mid
- if right < mid: then mid is behind left and start, so search for start with new bounds [mid + 1, right]
    - we know mid isn't start as well, so +1
- (else) if left <= mid and right => mid, then left is k

"""


nums = [9, 10, 11, 12, 13, 14, 15, 16, 17, 1, 2, 3, 4, 5, 6, 7, 8]
target = 3
length = len(nums)


left = 0
right = length - 1

start = left
while True:
    mid = (left + right)//2 
    mid_val = nums[mid]

    # mid - 1 is always valid because mid will never equal 0, cause then start is at 0 and the first check fails
    if mid_val <= nums[mid - 1]:
        start = mid
        break

    if nums[left] > mid_val:
        left += 1
        right = mid
    elif nums[right] < mid_val:
        left = mid + 1
    else:
        # left is the start
        start = left
        break

# start is the index of the original first element.
k = length - start 
k = 0 if k >= length else k

def get_ind(n):
    if n >= k:
        return n - k 
    else:
        return length - (k - n) 
def get_val(n):
    return nums[get_ind(n)]

left = 0
right = length - 1
ans = -1
while left <= right:
    mid = (left + right)//2
    mid_val = get_val(mid)

    if mid_val == target:
        ans = mid
        break

    if mid_val < target:
        left = mid + 1

    elif mid_val > target:
        right = mid - 1

print(get_ind(ans) if ans != -1 else ans)


    




