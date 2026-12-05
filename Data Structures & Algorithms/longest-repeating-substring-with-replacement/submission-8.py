class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0 
        max_freq_count = 0 
        window_freq_map = defaultdict(int)
        max_f = 0

        for r in range(len(s)):
            # add 
            window_freq_map[s[r]] += 1
            max_f = max(max_f, window_freq_map[s[r]])
            # validate 
            while (r - l  + 1) - max_f > k:
                window_freq_map[s[l]] -= 1
                l += 1
            # check 
            max_freq_count = max(r - l + 1, max_freq_count)
        
        return max_freq_count
    

# uppercase letters only --> O(1)
# choose up to k to replace
# return length of longest window
# s can nto be null 
# k > 1 


# brute: iterate for each char (n^2 / 1)
# optimal: dynamic sliding window + freq_map (n / 1)

# for / while 

# l
# max_freq_count
# window_freq_map = {}

# loop r 
    # add --> add to window
    # validate --> while --> size of windwo - max_freq > k  (reduce window)
    # check --> max (curr widwo and max_freq_count)

# return max_freq_count