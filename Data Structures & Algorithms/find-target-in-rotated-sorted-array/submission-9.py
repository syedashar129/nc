class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right, mid = 0, len(nums) - 1, 0
        
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            
            if nums[left] <= nums[mid]:
                if nums[left] <= target <= nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] <= target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1




# has been sorted 1 - N times
# return index of target or -1 
# input is unique --> no dupes --> no cleanup needed
# log n --> binary search 

# brute: sort and iterate until target is found --> nlogn / 1 
# optimal: binary search without sorting --> logn / 1

# left, right, mid
# while left <= right:
    # if mid --> return target 
    # calculate mid
    # if left is sorted
        # if target in left --> look in left
        # if target in right --> look in right 
    # else rigth is sorted
        # if target in right --> look in right
        # if target in left --> look in left 

# return -1 