class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        max_window_count = 0 
        window_set = set()

        for r, char in enumerate(s):
            # validate
            while char in window_set:
                window_set.remove(s[l])
                l+= 1
            # add 
            window_set.add(char)
            # set max
            max_window_count = max(r - l + 1, max_window_count)
        
        return max_window_count

    

# longest substring withgout dupes --> set as window
# can be empty 
# need count 

# brute: go thorugh each solution (N^2 / 1)
# optimal: n / 1

# left, right 
# max_window_count = 0 
# window_set = set()

# loop r in s
    # if s not in window_set --> add
    # --> validate
    # --> set max

# retrun max_window_count


