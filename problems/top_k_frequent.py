# Dec 23
# Top K Frequent Elements
# https://leetcode.com/problems/top-k-frequent-elements/description/

"""
First instinct: O(nlogn) via frequency aggregation O(n) then sorting on frequency

We can achieve O(n) though, because we know the possible range of values for frequency. Thus:
- count frequencies O(n) as before
- add each seen element + frequency to a dict keyed by 1-n frequencies.
- for output, just loop backwards on the keys for this dict until we get k
"""
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = {}
        for num in nums:
            if num in counts:
                counts[num] += 1
            else:
                counts[num] = 1

        freq = {(n+1):[] for n in range(len(nums))}

        for key, item in counts.items():
            freq[item].append(key)

        cur = 0
        ans = []
        for i in range(len(nums), 0, -1):
            for val in freq[i]:
                ans.append(val)
                cur+=1
                if cur == k:
                    return ans

        return ans

# Use the maximum of counts values instead of len(nums) to avoid extra work. 
# Even if the algorithm asymptotically was fine for Solution the practical run was slow because of that inefficiency.
class Solution1:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = {}
        for num in nums:
            if num in counts:
                counts[num] += 1
            else:
                counts[num] = 1

        freq = {(n+1):[] for n in range(max(counts.values()))}

        for key in counts:
            freq[counts[key]].append(key)

        cur = 0
        ans = []
        for i in range(max(counts.values()), 0, -1):
            for val in freq[i]:
                ans.append(val)
                cur+=1
                if cur == k:
                    return ans

        return ans

s = Solution()
print(s.topKFrequent([1,1,2,3,4,55,6,7,8,9,10,1,21,3,4,5,2,5,6], 2))
print(s.topKFrequent([1,1,2,55,6,6,6,6,6,6,7,8,9,10,1,21,3,4,5,2,5,6], 2))
        