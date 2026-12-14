class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # crate freq map 
        freq_t_map = defaultdict(int)
        for char in t:
            freq_t_map[char] += 1
        
        have = 0 
        need = len(freq_t_map)
        res_len = float("inf")
        res = [-1, -1]

        window = defaultdict(int)
        l = 0 

        for r, char in enumerate(s):
            # 1. add
            window[char] += 1
            if char in freq_t_map and freq_t_map[char] == window[char]:
                have+=1 

            # while valid --> get to invalid state to contineu 
            while have == need:
                # 2. check size 
                if (r - l  + 1) < res_len:
                    res_len =(r - l  + 1)
                    res = [l, r]
                # 3. validate (shrink)
                window[s[l]] -= 1
                if s[l] in freq_t_map and window[s[l]] < freq_t_map[s[l]]:
                    have -= 1
                l+=1
        
        l, r = res
        return s[l: r+1] if res_len != float("inf") else ""








# shorted substring with t in s 
# duplicate can exist --> freq map
# return string or ""
# s and t both not empty 
# s and t lowercase lettes --> O(1)
# return value (not count of min)

# early return

# brute: go through every scenario until t is satisfied in s --> n^2 / m
# optimal: sliding window w freq map --> n+m / 1 



# freq map of t
# have and need --> checklist 
# store indexes []

# loop r
    # 1. add
    # while valid
        # 2. check
        # 3. validate

# return valeus from indexes 