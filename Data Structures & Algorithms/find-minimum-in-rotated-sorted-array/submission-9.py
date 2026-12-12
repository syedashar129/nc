class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0 
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        
        return nums[right]

    
# rotated --> we know some part of it myst be sorted 
# logn --> binary search 
# unique

# brute: sort + take first index -- nlogn / 1
# optimal: binary serach -- logn / 1



# left = 0 
# right = end 
# min_value

# while left < right
    # mid
    # if mid > right --> go right
    # else --> go left

# return right_val