# Merge Intervals
# Dec 12

# https://leetcode.com/problems/merge-intervals/description/


"""
Pretty clear idea:
1. First sort
2. Then aggregate intervals by checking if the current left is left of the max encountered right.
    If true: then extend right accordingly, if not add the old interval and start a new one here.
3. Should be O(n) as we do O(1) work for each element; O(nlogn) with the pre-sort which allows the algorithm to work.
"""
intervals = [[1,3],[2,6],[8,10],[15,18]]


sorted_intervals = sorted(intervals, key = lambda x: x[0])

output_intervals = []
left = sorted_intervals[0][0]
right = sorted_intervals[0][1]
for interval in sorted_intervals:
    cur_left = interval[0]
    cur_right = interval[1]

    if cur_left <= right:
        right = max(right, cur_right)
        continue
    else:
        output_intervals.append([left, right])
        left = cur_left
        right = cur_right


output_intervals.append([left, right])

print(output_intervals)
