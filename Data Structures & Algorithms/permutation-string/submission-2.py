class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
             
        freq_map_s1 = defaultdict(int)
        for char in s1:
            freq_map_s1[char] += 1
        
        window = defaultdict(int)

        l = 0

        for r, char in enumerate(s2):
            # add
            window[char] += 1
            # validate
            if (r - l + 1) > len(s1):
                window[s2[l]] -= 1
                if window[s2[l]] == 0:
                    del window[s2[l]]
                l += 1
            # check --> return true
            if window ==  freq_map_s1:
                return True
        
        return False


    

# s1 in s2 -- true ||  # else --> false --> contains
# lowecase letters only -- o(1) space
# s1 and s2 are non empty 
# repeated --> freq_map 

# brute: goign through -- n^2 + m^2 / 1 // sort 
# optimal: sliding window w fixed size --> n + m / 1

# early check -- is s1 > s2
# freq_map of s1

# loop s2
    # add to window
    # validate window
    # check if we are done --> return true 
# retrun false 


# check
# valid 
# add
