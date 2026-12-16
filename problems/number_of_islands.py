# Number of Islands
# Dec 4
# https://leetcode.com/problems/number-of-islands/

from collections import deque

"""main idea:

(1) Traversing "breadth" first
1. Keep a visited set   
2. For each row, use mask to get all starting anchor points that have not been visited
3. For each island tile, bredth first down and right. Continue if island, stop if the next is a neighbour. 
4. Once returned, we have an island. Then continue on with the next value in the set that isn't visited AND is island
5. Iterate through each row. Each time +1. 

Runtime should be O(m*n) since we visited each tile once. Either it is 0 or gets visited.

REVISION: Actually no need to be clever. Just loop through, skipping seen.
"""

visited = set()
directions = (1, 0), (0, 1) # the movements we are allowed to compute.

input_array = [["1", "1", "0"], ["0", "0","1"], ["1", "0", "1"]] # should return 3

m = len(input_array) 
n = len(input_array[0])


def bfs(start: tuple):
    queue = deque()
    queue.append(start)
    while queue:
        cur = queue.pop()
        
        if cur in visited:
            continue
        

        visited.add(cur)
        curh, curw = cur

        if(input_array[curh][curw] == '1'):
            if curh < m - 1:
                queue.append((curh + 1, curw))

            if curw < n - 1:
                queue.append((curh, curw + 1))

            if curh > 0:
                queue.append((curh - 1, curw))

            if curw > 0:
                queue.append((curh, curw-1))

        else:
            continue
    


count = 0
for i in range(m):
    for j in range(n):
        if (i, j) not in visited and input_array[i][j] == "1":
            bfs((i, j))
            count+=1
print(count)



