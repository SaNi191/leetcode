# Clone Graph
# https://leetcode.com/problems/clone-graph/
# December 14

"""
Store a mapping of the clone of a node with the other node 
Why?: so when we are adding neighbours, we dont accidentally create another copy

We need to do neighbours after generating the nodes or else we will recurse indefinitely.
- could we do it in one recursion? probably...
- for now we have one recursion to create all the nodes, then one recursion to link the nodes
- it is actually possible, but would be annoying and this way is more clear in my mind

"""
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []




from typing import Optional
class Solution:
    def create(self, node):

        if node in self.copied:
            return self.copied[node]

        if node is None:
            return None
        
        cur = Node(node.val, None)
        self.copied[node] = cur

        if node.neighbors:
            for neighbor in node.neighbors:
                self.create(neighbor)

        return cur

    def connect(self, node):
        assert node in self.copied
        assert all(neighbor in self.copied for neighbor in node.neighbors)


        cur = self.copied[node]
        if cur in self.connected:
            return cur

        self.connected.add(cur)
        cur.neighbors = [self.connect(neighbor) for neighbor in node.neighbors]
        return cur

    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        
        self.copied = {}
        self.connected = set()
        new = self.create(node)
        self.connect(node)

        return new
    

if __name__ == "__main__":
    # square: 1-2-3-4-1
    a, b, c, d = Node(1), Node(2), Node(3), Node(4)
    a.neighbors = [b, d]
    b.neighbors = [a, c]
    c.neighbors = [b, d]
    d.neighbors = [a, c]

    clone = Solution().cloneGraph(a)

    seen, stack = {}, [clone]
    while stack:
        n = stack.pop()
        if n.val not in seen:
            seen[n.val] = n
            stack.extend(n.neighbors)

    assert {v: [m.val for m in n.neighbors] for v, n in seen.items()} == {1: [2, 4], 2: [1, 3], 3: [2, 4], 4: [1, 3]}
    assert all(n not in (a, b, c, d) for n in seen.values()), "not a deep copy"
    assert all(m is seen[m.val] for n in seen.values() for m in n.neighbors), "duplicate copies"
    print("ok")
