class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # freq map (t)
        freq_t = defaultdict(int) # X : 2, Y : 1 Z : 1
        for char in t:
            freq_t[char] += 1

        have, need = 0, len(freq_t)
        window = defaultdict(int)  # X : 2, Y : 1 Z : 1
        res = [-1, -1]
        min_length = float("inf")
        l = 0

        # need == have ? 

        if len(t) > len(s):
            return ""

        for r in range(len(s)):
            # add char to window 
            char = s[r]
            window[char] += 1

            # match check
            if char in freq_t and window[char] == freq_t[char]:
                have += 1
            
            # shrink window
            while have == need:
                size_of_window = (r - l + 1)
                if size_of_window < min_length: 
                   res = [l,r]
                   min_length = size_of_window

                left_char = s[l]
                window[left_char] -= 1
                if left_char in freq_t and window[left_char] < freq_t[left_char]:
                    have -= 1 # break the loop 
                l += 1

        l, r = res
        return s[l : r + 1] if min_length != float("inf") else ""

    
# shortest substring of t in s (including duplicates)
# return "" if substring does not exist 
# correct --> unique 
# s and t both non empty 
# content not count --> 

# sliding window = n (s) / n (worst case)

# min = ""
# window = ""
# loop s 
    # if not window --> when s contains some letter from t (start windpow)

    # if all of t is in current window--> min(len(min), len(window)) + chop from beginning
    # else --> add to window

# return min