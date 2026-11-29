class Solution:
    def isValid(self, s: str) -> bool:
        opening_bracket_stack = []
        bracket_map = {
            '[' : ']',
            '{' : '}',
            '(' : ')'
        }

        for bracket in s:
            if bracket in bracket_map: # open
                opening_bracket_stack.append(bracket)
            else: # closing
                if opening_bracket_stack and bracket_map[opening_bracket_stack[-1]] == bracket:
                    opening_bracket_stack.pop()
                else:
                    return False

        return not opening_bracket_stack

    
# tru --> if valid 
# false --> if not valid 

# brute: n^2 / 1 n--> {} [] ()
# optimal: n / n --> stack and map

# stack 
# map 

# loop s
    # if opening --> add to stack
    # if closing --> check top of stack and if matches from map --> pop

# return not stack