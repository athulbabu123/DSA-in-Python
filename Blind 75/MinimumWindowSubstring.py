# LeetCode 76
# https://leetcode.com/problems/minimum-window-substring/description/
# Sliding Window
# Solution Link(video)  youtube.com/watch?v=jSto0O4AJbM&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=51

def minWindow(s,t):
    # We are given two strings s and t. We need to return the minimum window that has all the characters of t in it.
    # We use two hashmaps - one for s and one for t
    countT = {} # This is for t
    window = {} # This is for s
    # We first build the hashmap of t
    for c in t:
        countT[c] = 1 + countT.get(c,0)
    # Now that we have build the hashmap of t, now we can iterate through s
    # We use l and r for left and right of our window
    l = 0
    # We need res as our result, it is going to have the left and right of window. Initially it is [-1,-1]
    res = [-1,-1]
    # Also we need resLength which is the length of the window. We need this because when we get a valid window, we need to check if this is the minimum window. Initially it is going to be positive infinity.
    resLen = float('inf')
    # We use have and need for comparing whether we have a valid window or not
    have, need = 0,len(countT)
    # We use r for iterating, r gives the right of our window
    for r in range(len(s)):
        c = s[r]
        # We first update the count(hashmap) of our window
        window[c] = 1 + window.get(c,0)

        # Now we need to know if this is in t and whether the count of the character is same in our window and in t
        if c in countT and countT[c] == window[c]:
            # Then we need to update have
            have += 1
        
        while have == need: # While we have a valid window
            # We first need to check if this window is the minimum window
            if (r-l+1) < resLen: # (r-l+1) is the window size
                # If this is the minimum window, we update res and resLen
                res = [l,r]
                resLen = (r-l+1)
            # Now we need to pop from left
            window[s[l]] -= 1
            # Now if it is in t and we lost the required count of that character, then we need to update have
            if s[l] in countT and window[s[l]] < countT[s[l]]:
                have -= 1
            # Now we need to shrink our window
            l += 1
    # In the end, we will have the window in res, return the string in that window
    return s[res[0]:res[1]+1]