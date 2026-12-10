# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        x = head
        y = head

        for i in range(left - 1):
            x = x.next

        for i in range(right - 1):
            y = y.next

        while left < right:
            temp = x.val
            x.val = y.val
            y.val = temp

            x = x.next
            left += 1

            prev = head
            for i in range(right - 2):
                prev = prev.next

            y = prev
            right -= 1

        return head
        