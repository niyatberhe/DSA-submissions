# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        lst=[]
        cur=head
        num=0
        while cur:
            lst.append(cur.val)
            cur=cur.next
        for i in range(len(lst)-1,-1,-1):
            num+=lst[i]*(2**(len(lst)-i-1))
        
        return num