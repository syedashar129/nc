class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_freq_map = defaultdict(int)
        for char in s1:
            s1_freq_map[char] += 1

        l = 0
        r = 0
        window_freq_map = defaultdict(int)

        for r in range(len(s2)):
            # add 
            window_freq_map[s2[r]] += 1
            # validate 
            if (r - l + 1) > len(s1):
                window_freq_map[s2[l]] -= 1
                if window_freq_map[s2[l]] == 0:
                    del window_freq_map[s2[l]]
                l+=1
            # check
            if window_freq_map == s1_freq_map:
                return True 
            
        
        return False


    
# s2 contains s1 --> tru else false
# lowercase letters only --> o(1) + no norm 
# permuation --> freq map

# brute: go through every s1 character by charecter in s2 --> (n * m^2 / 1)
# optimal: freq map + sliding window (m / 1)

# store freq_map of s1 {a: 1, b: 1, c: 1}
# window_freq_map = {}
# loop s2:
    # if char in s1_freq_map --> add to window
    #  --> validate on size
    # chceck --> s1 map == window map? 

# return false

# add 
# validate 
# check