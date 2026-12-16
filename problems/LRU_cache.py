# LRU Cache
# https://leetcode.com/problems/lru-cache/description/

# Dec 13

"""
Idea:
- store as kvps in a dict, keyed by the value, value by step (advance 1 step per operation)
- if added or accessed again, update step to current
- pop safely
- track 


Nevermind that doesnt work. Because finding the oldest is still O(n)

To be O(1) we need a linked list to store ordering. We just need to store information about the tail.
"""
class Node:
    def __init__(self, key, val, parent = None, child = None) -> None:
        self.next = child
        self.prev = parent
        self.val = val
        self.key = key

class LRUCache:
    def __init__(self, capacity: int) -> None:

        # Hashmap
        self.cache = {}
        self.capacity = capacity
        self.used_capacity = 0

        # Linked list setup
        self.head = Node(-1, -1, None, None)
        self.tail = Node(-1, -1, self.head, None)

        self.head.next = self.tail

    def update(self, node):
        cur_node = node
        if cur_node.next:
            cur_node.next.prev = cur_node.prev
        if cur_node.prev:
            cur_node.prev.next = cur_node.next

        cur_node.next = self.head.next
        cur_node.prev = self.head
        
        if self.head.next:
            self.head.next.prev = cur_node

        self.head.next = cur_node
        return cur_node

    def remove(self):
        if self.tail.prev == self.head:
            return

        if not self.tail.prev:
            return
        
        target = self.tail.prev
        target.prev.next = target.next
        target.next.prev = target.prev

        self.cache.pop(target.key)
        self.used_capacity -= 1
        return


    def add(self, key, val):
        node = Node(key, val)
        self.used_capacity += 1

        self.cache[key] = self.update(node)
        return 

    def get(self, key: int):
        if key in self.cache:
            node = self.update(self.cache[key])
            return node.val
        return -1

    def put(self, key: int, val: int):
        if key in self.cache:
            node = self.update(self.cache[key])
            node.val = val
        else:
            self.add(key, val)
            if self.used_capacity > self.capacity:
                self.remove()
        

# lRUCache =  LRUCache(2)
# print(lRUCache.cache)
# lRUCache.put(1, 1) # cache is {1=1}
# print(lRUCache.cache)
# lRUCache.put(2, 2) # cache is {1=1, 2=2}
# print(lRUCache.cache)
# print(lRUCache.get(1))   # return 1
# print(lRUCache.cache)
# lRUCache.put(3, 3) # LRU key was 2, evicts key 2, cache is {1=1, 3=3}
# print(lRUCache.cache)
# print(lRUCache.get(2))   # returns -1 (not found)
# print(lRUCache.cache)
# lRUCache.put(4, 4) # LRU key was 1, evicts key 1, cache is {4=4, 3=3}
# print(lRUCache.cache)
# print(lRUCache.get(1))   # return -1 (not found)
# print(lRUCache.cache)
# print(lRUCache.get(3))  # return 3
# print(lRUCache.cache)
# print(lRUCache.get(4))   # return 4
# print(lRUCache.cache)





