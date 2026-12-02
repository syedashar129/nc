class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False 

        s1_ord = [0] * 26
        window_ord = [0] * 26 

        for idx, char in enumerate(s1):
            s1_ord[ord(s1[idx]) - ord('a')] += 1
            window_ord[ord(s2[idx]) - ord('a')] += 1
        
        if s1_ord == window_ord: return True 

        for r_idx in range(len(s1), len(s2)):
            window_ord[ord(s2[r_idx]) - ord('a')] += 1
            left_val = s2[r_idx - len(s1)]
            window_ord[ord(left_val) - ord('a')] -= 1

            if window_ord == s1_ord: return True

        
        return False

    
# true --> s2 perm of s1
# perm of s1 in s2
# only lowercase chars
# both will be non-empty

# perm --> any order of the string

# brute: 
# optimal: 

# earluy return --> if size not same --> return false 
# s1 = ord
# window = ord (s2)

# loop s1 --> build window 

# early return: size check --> return true 

# loop s2 from after s1
    # update windwo
    # check if s1 and window same --> return True

# return False

# m / 1