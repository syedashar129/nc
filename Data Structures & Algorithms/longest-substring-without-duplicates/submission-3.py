class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        max_length = 0 
        window = set()

        for r in range(len(s)):
            right_value = s[r]
            while right_value in window:
                window.remove(s[l])
                l += 1
            window.add(right_value)
            max_length = max(max_length, r - l + 1)
        return max_length



# length of longest substring without DUPES
# can be empty and ASCII

# brute: going through each letter by letter --> n^2 / 1
# optimal: 2 pointer (sliding window) --> n / 1

# left 0 and right 0 
# max_length 
# window = set()

# iterate right till end of s 
    # while right value != left value 
        # left+=1 
        # remove from window 
    # add to window
    
    # take max of curr length (r - l + 1 and max length

# return max_length

# abcc 
#  