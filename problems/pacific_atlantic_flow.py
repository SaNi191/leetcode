# Pacific Atlantic Water Flow
# Dec 20
# https://leetcode.com/problems/pacific-atlantic-water-flow/description/


"""
Idea: BFS starting from border
- add all border tiles to BFS queue for atlantic and pacific respectively and mark as visited
- for each tile in each queue, look for neighbours in N/W/S/E that have a greater or equal elevation
- if greater than or equal in elevation, add to associated queue and mark as visited in that ocean_set
- continue until fully traversed. 
- return the union of the two ocean_sets.

Pacific initial is all 0 in w, h
Atlantic initial is all m in h, n in w

"""


from collections import deque


class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        visited_pacific = set()
        visited_atlantic = set()
        pacific_queue = deque()
        atlantic_queue = deque()

        m = len(heights)
        n = len(heights[0])
        for i, val in enumerate(heights[0]):
            pacific_queue.append((0, i))
            visited_pacific.add((0, i))

        for i, row in enumerate(heights):
            pacific_queue.append((i, 0))
            visited_pacific.add((i, 0))
            atlantic_queue.append((i, n - 1))
            visited_atlantic.add((i, n-1))

        for i, val in enumerate(heights[m - 1]):
            atlantic_queue.append((m - 1, i))
            visited_atlantic.add((m-1, i))

        while pacific_queue:
            curh, curw = pacific_queue.popleft()

            for direction in directions:
                next_pos = (curh + direction[0], curw + direction[1])
                if next_pos in visited_pacific:
                    continue
                    
                if 0 <= next_pos[0] < m and 0 <= next_pos[1] < n and heights[next_pos[0]][next_pos[1]] >= heights[curh][curw]:
                    visited_pacific.add(next_pos)
                    pacific_queue.append(next_pos)

        while atlantic_queue:
            curh, curw = atlantic_queue.popleft()

            for direction in directions:
                next_pos = (curh + direction[0], curw + direction[1])
                if next_pos in visited_atlantic:
                    continue
                    
                if 0 <= next_pos[0] < m and 0 <= next_pos[1] < n and heights[next_pos[0]][next_pos[1]] >= heights[curh][curw]:
                    visited_atlantic.add(next_pos)
                    atlantic_queue.append(next_pos)

        return [list(x) for x in visited_atlantic.intersection(visited_pacific)]

if __name__ == "__main__":
    s = Solution()
    heights = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]
    exp = sorted([[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]])
    output = sorted(s.pacificAtlantic(heights))
    print(exp, output, exp == output, sep = "\n")