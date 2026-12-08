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
    def isPalindrome(self, head: ListNode | None) -> bool:

        c=head
        m=self.midl(c)
        re=self.rev(m)
        while re:
            if c.val!=re.val:
                return False
            c=c.next
            re=re.next
        return True