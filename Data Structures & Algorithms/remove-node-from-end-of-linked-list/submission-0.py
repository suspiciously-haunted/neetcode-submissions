# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        slow, fast = head, head
        prev = None
        i = 0
        while i<n and fast:
            fast = fast.next
            i+=1
        while fast:
            fast = fast.next
            prev = slow
            slow = slow.next
        if prev:
            prev.next = slow.next
        else:
            return slow.next
        return head
        