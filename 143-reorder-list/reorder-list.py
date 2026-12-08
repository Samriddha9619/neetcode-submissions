# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def midl(self,head):
            s,f=head,head
            while f and f.next:
                s=s.next
                f=f.next.next
            return s
    def rev(self,head):
            cur=head
            p=None
            while cur:
                temp=cur.next
                cur.next=p
                p=cur
                cur=temp
            return p
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        cur=head
        m=self.midl(head)
        re=self.rev(m)
        while re.next:
            temp1=cur.next
            temp2=re.next
            
            cur.next=re
            re.next=temp1

            cur=temp1
            re=temp2
            
            