# Dec 25 - Merry Christmas!
# Lowest Common Ancestor of a Binary Tree
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/description/


"""
Since Binary Trees have no ordering properties, we cannot take advantage of any value ordering to shorten the search.
Idea:
- bfs: first find p or q. If found, set path to p/q and continue searching until both have been found.
- Then: loop backwards through the two paths to find the first equivalent node (first matching ancestor)

"""
from collections import deque

class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        queue = deque()
        p_found = False
        q_found = False
        p_path = []
        q_path = []

        queue.append((root, []))
        while queue and not (p_found and q_found):
            cur = queue.popleft()
            path = cur[1].copy()
            path.append(cur[0])

            if cur[0] == p:
                p_found = True
                p_path = path
                
            elif cur[0] == q:
                q_found = True
                
                q_path = path
        
            if cur[0].left:
                queue.append((cur[0].left, path))

            if cur[0].right:
                queue.append((cur[0].right, path))

        # print(*[p.val for p in p_path])
        # print(*[q.val for q in q_path])
        for i in range(min(len(p_path), len(q_path)) - 1, -1, -1):
            if p_path[i] == q_path[i]:
                return p_path[i]

"""
Note: terribly inefficient. Will refine later.
"""