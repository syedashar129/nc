class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq_map = defaultdict(int) # 
        l, r = 0, 0
        max_freq = 0
        longest_char_count = 0

        for r in range(len(s)):
            freq_map[s[r]] += 1
            max_freq = max(max_freq,freq_map[s[r]])

            while (r - l + 1) - max_freq > k:
                freq_map[s[l]] -= 1
                l+=1
            longest_char_count = max (longest_char_count, r - l + 1)
        return longest_char_count


# uppercase english, and replace any k chars
# AT MOST k 
# return length of longest substring with on char
# s = non empty 
# k = can be empty 


# brute: look at every solution with k--> n^2 / 1
# optimal: 2 pointer (parallel) --> n / 1

# freq_map 
# left, right
# max
# longest_char_count 
# move right pointer 
    # add r to freq map
    # calculate max_freq
    # while window_size - max_freq > k
        # dectement left in freq map
        # move left --> 
    # max(size of window, longest_char_count)

# return longest_char_count