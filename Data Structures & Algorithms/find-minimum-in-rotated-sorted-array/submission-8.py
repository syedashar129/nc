class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]: # low exists on the right side
                left = mid + 1
            else: # somewhere on the left
                right = mid

        return nums[left] 


# rotated --> 
# find the miniumum 
# everythign unique --> no dupes
# logn --> binarys earch
# non empty nums 
# nums can have - numbers

# brute: iterate and find min --> n / 1 / sort and grab 1st index --> nlogn / 1
# optimal: binary search --> logn / 1

# left, right
# while left < right
    # mid 
    # if right < mid --> right side has min (exclude mid)
    # else --> left side has min ()

# return left

