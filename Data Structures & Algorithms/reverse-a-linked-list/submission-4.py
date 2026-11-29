# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev = None

        while curr:
            nxt = curr.next 
            curr.next = prev 
            prev = curr
            curr = nxt
        
        return prev

# revere the list + return the new head 
# can be empty and negative

# brute:
# optimal: n / 1


# curr 
# prev = None

# while curr:
    # next save 
    # curr --> prev 
    # prev = curr
    # curr --> next

# return prev
