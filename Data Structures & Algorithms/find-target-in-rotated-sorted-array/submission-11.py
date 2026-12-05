class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            if target == nums[mid]:
                return mid
            
            if nums[l] <= nums[mid]:
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1
        return -1 


    

# return index or -1 
# logn --> binary search 
# can be neg 
# can not be 0 
# no dupes


# brute:iterate and find target (n / 1)
# optimal: binary search (logn / 1)

# l, r
# while l <= r 
    # mid 
    # if target == mid --> return mid
    # check on left side if sorted
        # if target in left side --> search left 
        # else --> search right 
    # else --> check right sied 
        # if target in right side --> search right 
        # else --> search left 
    
# return -1 
