class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l = 0 
        freq_map_t = defaultdict(int)
        for char in t:
            freq_map_t[char] += 1
        res = [-1, -1]
        need = len(freq_map_t)
        window = defaultdict(int)
        have = 0 
        res_len = float("inf")


        for r, char in enumerate(s):
            # add to window
            window[char] += 1
            if char in freq_map_t and window[char] == freq_map_t[char]:
                have += 1

            # validate
            while need == have:
                # record best 
                if (r - l + 1) < res_len:
                    res = [l, r]
                    res_len = r - l + 1
                # move
                # 1. if window is becomign invalid --> decrement have
                if s[l] in freq_map_t and window[s[l]] == freq_map_t[s[l]]:
                    have -= 1
                #2. move the L pointer
                window[s[l]] -= 1
                l += 1
                
        l, r = res        
        return s[l : r + 1] if res_len != float("inf") else ""

    

# smallest substring including t in s 
# dupes allowed --> freq map 
# return "" if not 
# both at least 1
# english chars only --> O(1) space

# brute: iterate every single possibility --> n^2 / 1
# optimal: sliding windwo w/ freq map --> n / 1

# l = 0 
# freq_map t 
# res = [] --> best indexes

# loop r in s 
    # add --> add to window
    # validate --> shrink window 
    # check --> get best res based on length

# return res / ""

