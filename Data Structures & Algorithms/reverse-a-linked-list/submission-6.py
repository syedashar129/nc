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
            nxt = curr.next # 1
            curr.next = prev  # 0 --> None 
            prev = curr # 0 
            curr = nxt # 1 
        
        return prev

    

# brute: collect --> reverse --> turn back into linkekd lost (n / n)
# optimal: revrese in place (n / 1)

# curr = head 
# prev = None 
# while curr
    # nxt = curr.next 
    # curr.next = prev
    # prev = curr 
    # curr = curr.next

# return prev