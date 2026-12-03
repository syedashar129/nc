class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        bracket_map = {
            '[' :  ']',
            '(' : ')',
            '{' : '}'
        }

        for char in s:
            if char in bracket_map: # open
                stack.append(char)
            else: # closing 
                if stack and bracket_map[stack[-1]] == char:
                    stack.pop()
                else:
                    return False
        
        return not stack


# open bracket --> closed by closed bracker (pairs)
# correct order
# return bool
# non empty input 

# brute: string replacing --> N^2 / n
# optimal: stack + map --> n / n

# stack
# map: pairings

# loop s 
    # if opening bracket --> add to stack 
    # else --> 
        # if check last stack + check if paired --> pop from stack
        # else --> return False

# return not stack

