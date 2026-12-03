class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        start = 0 
        end = len(numbers) - 1

        while start < end:
            start_val, end_val = numbers[start], numbers[end]
            total = start_val + end_val

            if total == target:
                return [start+1, end+1]
            elif total > target:
                end-=1
            else:
                start+=1

    
# asc --> 2 pointers 
# 1 index --> add in the return 
# index1 < index2 --> while loop
# 1 valid solution --> yes return 
# O(1) space --> 2 pointer

# brute: hashmap count --> n / n 
# optimal: converging 2 pointers --> n / 1

# start, end 
# while start < end:
    # total = start_val + end_val
    # if total == target --> return [start+1, end+1]
    # elif total > target --> reduce right side 
    # else --> increase lefrt side
