class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev=None
        temp=head
        while temp:
            nn=temp.next
            temp.next=prev
            prev=temp
            temp=nn
        return prev