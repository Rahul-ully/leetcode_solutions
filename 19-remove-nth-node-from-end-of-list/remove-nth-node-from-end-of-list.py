# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode :
        c=0
        temp=head
        while temp:
            c+=1
            temp=temp.next
        if c==n:
            return head.next
        temp=head
        for i in range(c-n-1):
            temp=temp.next
        temp.next=temp.next.next
        return head


        
        