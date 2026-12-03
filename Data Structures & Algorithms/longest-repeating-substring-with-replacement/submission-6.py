class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq_map = defaultdict(int)
        max_substring_count = 0
        freq_max = 0 
        l, r = 0, 0

        for r, char in enumerate(s):
            # add to window --> freq_map 
            freq_map[char] += 1
            # freq_max update
            freq_max = max(freq_map[char], freq_max)

            # valid check --> shorten window 
            while (r - l + 1) - freq_max > k:
                freq_map[s[l]] -=1 
                l += 1
            
            # check on max substring on valid 
            if (r - l + 1) > max_substring_count:
                max_substring_count = (r - l + 1)
        
        return max_substring_count
    

# s --> only uppercase english charcaters
# k --> choose up to k charceters to replace 
# return COUNT of longest subsstring \

# s is 1+
# k can be 0 


# brute: go through every option --> n^2 / 1
# optimal: dynamic sliding window --> n / 1

# keep track of majority COUNT window_length - majority count <=k 
# max_substring_count = max(inf)


# freq_map --> keeps track of the letters in curr window
# max_substring_count = max(-inf)
# freq_max = 0 


# loop s
    # add to window (freq_map)
    # freq_max update
    # valid check --> while shorten windwo (while window_size - max_frew > k)
    # if window_size > max_substring_count:
        # max_substring_count = window_size

# return max_substring_count








