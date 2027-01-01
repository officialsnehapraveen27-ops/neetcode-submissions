# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        
        if not head:
            return 
        
        dummy=[]

        node=head

        while node:

            dummy.append(node)
            node=node.next
        
        n=len(dummy)

        front=0
        last=n-1

        while front < last:


            dummy[front].next= dummy[last]
            front+=1
            

            if front == last:

                break

            dummy[last].next=dummy[front]
            last-=1
        
        dummy[front].next=None
        


        