class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def merge_two(self, a, b):
        dummy = ListNode(0)
        tail = dummy

        while a and b:
            if a.val <= b.val:
                tail.next = a
                a = a.next
            else:
                tail.next = b
                b = b.next

            tail = tail.next

        tail.next = a or b

        return dummy.next

    def mergeKSortedLists(self, heads):
        if not heads:
            return None

        n = len(heads)
        step = 1

        while step < n:
            for i in range(0, n - step, step * 2):
                heads[i] = self.merge_two(heads[i], heads[i + step])

            step *= 2

        return heads[0]