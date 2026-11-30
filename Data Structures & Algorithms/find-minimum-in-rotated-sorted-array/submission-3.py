class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            mid = (l + r) // 2
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
        return nums[r]


# it has been rotated --> at least one half sorted
# unique --> no dupes
# return min element of array 

# logn --> binary search 


# brute: go through and track min and return min --> n / 1
        # sort the nums and grab first one --> n log n / 1
# optimal: binary search --> logn / 1

# left, right
# while left < right
    # calculate mid
    # if nums[mid] > nums[right] --> left = mid + 1
    # else (min in left) --> right = mid 

# return nums[mid]