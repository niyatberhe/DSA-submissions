# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        dummy=ListNode(0,head)
        prev,cur=dummy,head

        while cur and cur.next:
            nxt=cur.next.next
            tmp=cur.next
            tmp.next=cur
            cur.next=nxt
            prev.next=tmp
            prev,cur=cur,nxt
        
        return dummy.next