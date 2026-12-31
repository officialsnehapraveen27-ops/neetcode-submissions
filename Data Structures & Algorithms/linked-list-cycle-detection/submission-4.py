# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        #Floyd's cycle detection/tortoise-hare 

        slow=head
        fast=head

        #if list only has one element or is empty (non circular)
        if not head or head.next == None:
            return False
        #conditions to ensure the list is not linear
        while fast!= None and fast.next!=None :

            slow=slow.next
            fast=fast.next.next
            if slow == fast:

                return True
        
        return False

        