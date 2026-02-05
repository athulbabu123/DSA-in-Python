# LeetCode 20
# https://leetcode.com/problems/valid-parentheses/
# Stack
# Solution Link(video) https://www.youtube.com/watch?v=7-_V-ufnF4c

def isValid(s):
    # So we are given a string that consists of parentheses. We need to return if they are valid- 1) all open parentheses are closed and 2) all open parentheses are closed in the correct order.
    # We use hashmap for this
    # In the hashmap, we set each closing parentheses to open parentheses
    hashmap = {')':'(',']':'[','}':'{'}
    # We need a stack for this problem
    stk = []
    # We iterate through each character in s
    for c in s:
        # If c is not in hashmap, meaning it is an open parentheses, so we append it to stk
        if c not in hashmap:
            stk.append(c)
        # If that is not the case, then it is a closing parentheses
        else:
            # There is two possibility, the stk can be empty or non empty
            # If the stack is empty, then we cannot match(close) this parentheses, so we return False
            if not stk:
                return False
            # Else, we pop an item from the stk.
            else:
                popped = stk.pop()
                # If the popped item does not match with the hashmap[c], then the ordering of closing is incorrect, so we return False
                if popped != hashmap[c]:
                    return False
    # In the end, if the stk contains any element, return False, else, return True
    return not stk