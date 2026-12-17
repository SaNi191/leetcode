# https://leetcode.com/problems/binary-tree-right-side-view/description/
# Binary Tree Right Side View

# Dec 16
"""
Should be pretty simple.

- search with rightwards priority
- keep a dict mapped by level as key, the first you see of that level is the right-most (using the rightwards priority search) 
- (or we keep a levels list with index = level, then check via len(levels))
easiest to write recursively passing in level + 1 per child
"""
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        self.levels = []
        def search(node, level):
            if not node:
                return None

            # use convention that root is on level 0
            if level >= len(self.levels):
                self.levels.append(node.val)

            if node.right:
                search(node.right, level + 1) 

            if node.left:
                search(node.left, level + 1)

        search(root, 0)

        return self.levels


def build_tree(values):
    """Build a tree from a LeetCode-style level-order list, e.g. [1, 2, 3, None, 5]."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    for node in queue:
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


if __name__ == "__main__":
    s = Solution()
    assert s.rightSideView(build_tree([1, 2, 3, None, 5, None, 4])) == [1, 3, 4]
    assert s.rightSideView(build_tree([1, 2, 3, 4, None, None, None, 5])) == [1, 3, 4, 5]
    assert s.rightSideView(build_tree([1, None, 3])) == [1, 3]
    assert s.rightSideView(build_tree([])) == []
    print("all passed")


    print(s.rightSideView(build_tree([int(x) if x != "null" else None for x in input().split()])))

