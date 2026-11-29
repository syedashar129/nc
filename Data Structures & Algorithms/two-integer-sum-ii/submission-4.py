class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0 
        right = len(numbers) - 1

        while left < right:
            left_val = numbers[left]
            right_val = numbers[right]

            if left_val + right_val == target:
                return [left + 1, right + 1]
            elif left_val + right_val > target:
                right -= 1
            elif left_val + right_val < target:
                left += 1

    

# asc order 
# starts at 1 
# index1 != index2, index1 < index2
# 1 solution 

# 2 pointer sol 

# brute: use hashmap n / n
# optimal: 2 pointer converging n / 1

# left = 0 
# right = last index

# while left < right
    # left value
    # right value 

    # if left value + right value == target --> return [left, right]
    # elif left value + right value > target --> lower right 
    # elif left value + right value < target --> up right 


