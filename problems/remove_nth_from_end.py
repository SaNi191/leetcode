# Remove nth node from end of list
# https://leetcode.com/problems/remove-nth-node-from-end-of-list/description/


"""
Light work.

Append seen node references to a list
Once we reach the end we get length of this list, then subtract n to get the index of the target node
Then its simple, get x = len(all) - n and set (x-1).next = x.next

"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:

    temp = ListNode(-1, head)
    seen = [temp]

    cur = head
    if cur is None:
        return None

    
    while cur is not None:
        seen.append(cur)
        cur = cur.next


    target_node = seen[-n]

    # this will always exist as long as n <= length of linked list headed by head
    seen[-(n + 1)].next = target_node.next

    return temp.next


def build_list(vals: list[int]) -> ListNode | None:
    dummy = ListNode()
    cur = dummy
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(head: ListNode | None) -> list[int]:
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    head = build_list([int(i) for i in input().split()])
    target = int(input())
    print(to_list(removeNthFromEnd(None, head, target)))  # [1, 2, 3, 5]


