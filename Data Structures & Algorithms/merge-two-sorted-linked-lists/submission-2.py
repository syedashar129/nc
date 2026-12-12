# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy 

        while list1 and list2:
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next
        curr.next = list1 or list2
        return dummy.next
        
    

# merge 2 sorted linked lists into 1 sorted list 
# can have negative values 
# can be empty 

# brute: collect all in a list + sort -- n+mlogn+m/ n+m
# optimal: dummy node -- n+m / 1

# create a dummy node
# curr = dummy
# list2 pointer index
# loop list1 and list2
    # if list1 val <= list2val --> add list1 val as next + move ahead
    # else --> add list2 val as next + move ahead

# add list2 if not empty 
# return dummy.next