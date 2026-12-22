# Sort Colours
# Dec 21
# https://leetcode.com/problems/sort-colors/description/


"""
Idea:
Keep a counter of seen 0s in first pass. For each seen 0, swap it with nums[seen_0] then append 1 to seen_0.
Once we reach end of nums, start again at nums[seen_1] where seen_1 = seen_0  and repeat for 1s
2s will naturally be sorted


This will be O(n) however it wont be just one pass as we need to repeat for 1-2s


Post Mortem: 
- can be more efficient (one pass only) by implementing a 2-counter as well (always at back)
- then when we encounter 0 we swap using seen_0, if 2 then we swap using len(nums) - seen_2 - 1. 
"""
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        def swap(id1, id2):
            temp = nums[id1]
            nums[id1] = nums[id2]
            nums[id2] = temp

        seen_0 = 0
        for i, val in enumerate(nums):
            if val == 0:
                swap(i, seen_0)
                seen_0 += 1

        seen_1 = seen_0
        for i, val in enumerate(nums):
            if val == 1:
                swap(i, seen_1)
                seen_1 += 1
        
if __name__ == "__main__":
    nums = [0, 0, 1, 1, 2, 2, 0, 1, 2, 1, 0, 1, 1, 2, 2, 0, 0]
    s = Solution()
    s.sortColors(nums)
    print(nums)