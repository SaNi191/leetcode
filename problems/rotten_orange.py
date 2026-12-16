# Rotting Orange
# https://leetcode.com/problems/rotting-oranges/description/
# Dec 9

from collections import deque

"""
Idea: first intuition, probably a BFS

1. Add to queue every rotten orange (with step = 0)
2. Then do BFS with each time you add a neighbour increasing the step by 1. 
3. Report the highest step encountered
4. Finally: loop through the set again with visited masked, if there are any oranges left return -1, else return max_step
"""
def max_steps(orange_field):

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    m = len(orange_field)
    n = len(orange_field[0])

    visited = set()
    queue = deque()

    for i, row in enumerate(orange_field):
        for j, val in enumerate(row):
            if val == 2:
                queue.append(((i, j), 0))

    max_step = 0
    while queue:
        cur_pos, cur_step = queue.popleft()
        i, j = cur_pos

        max_step = max(max_step, cur_step)
        for (di,dj) in directions:
            ci = di + i
            cj = dj + j

            if (ci, cj) in visited:
                continue
            visited.add((ci, cj))

            if 0 <= ci < m and 0 <= cj < n and orange_field[ci][cj] == 1:
                orange_field[ci][cj] = 2
                queue.append(((ci, cj), cur_step + 1))

    for row in orange_field:
        for val in row:
            if val == 1:
                return -1


    return max_step

    
        
import random 

m, n = 8, 8
grid = [random.choices((0, 1, 2), k=n) for _ in range(m)]
print(*grid, sep="\n\n")
print(max_steps(grid))




            

# Post mortem:
# A pretty straightforward BFS on a grid with mutations, then a final loop through to check