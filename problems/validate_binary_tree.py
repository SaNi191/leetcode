# Validate Binary Search Tree.
# https://leetcode.com/problems/validate-binary-search-tree/description/

# Dec 8


"""
Idea: Recursive solution
- the tree is a bst if:
    - the left node is less than root, and the max found in left tree is less than root.
    - AND right node is greater than root, and the min found in right tree is less than root.
    - furthermore: both left subtree and right subtree are BSTs

recursively: check root_val > check_bst(left_node).max and root_val < check_bst(right_node).min
- check_bst(node) return a tuple (is_bst: bool, max, min)
"""
class Node:
    def __init__(self, val, left, right) -> None:
        self.val = val
        self.left = left 
        self.right = right 
        
def check_bst(node: Node) -> tuple:
    self_min = node.val
    self_max = node.val

    if node.left:
        left_tree_valid, tree_max, tree_min = check_bst(node.left)
        if not left_tree_valid:
            return (False, 0, 0)
        if node.val <= tree_max:
            return (False, 0, 0)

        self_min = tree_min

    if node.right:
        right_tree_valid, tree_max, tree_min = check_bst(node.right)
        if not right_tree_valid:
            return (False, 0, 0)
        if node.val >= tree_min:
            return (False, 0, 0)

        self_max = tree_max

    return (True, self_max, self_min)

node = Node(1, Node(0, None, None), Node(3, None, None))
print(True if not node else check_bst(node)[0])



    