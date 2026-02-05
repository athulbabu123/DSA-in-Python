# LeetCode 424
# https://leetcode.com/problems/longest-repeating-character-replacement/description/
# Two Pointer
# Solution Link(video) https://www.youtube.com/watch?v=gqXU1UyA8pk&list=PLot-Xpze53ldVwtstag2TL4HQhAnC8ATf&index=50

def characterReplacement(s,k):
    # We use two pointer approach. We set l = 0
    l = 0
    # res is our answer, initially it is 0
    res = 0
    # We need to count the occurence of each character, so we use a hashmap for that
    count = {}
    # We iterate through the string
    for r in range(len(s)):
        # We count the occurence of character and update the hashmap
        count[s[r]] = 1 + count.get(s[r],0)

        # Now we need to know if we have enough character replacements left. If it is not the case, we need to shrink the window
        while (r-l+1) - max(count.values()) > k: # This is the number of replacements to be made to make the window valid
            count[s[l]] -= 1
            l += 1
        # If we have, then we update res
        res = max(res,(r-l+1)) # (r-l+1) is the window size
    # In the end, return the answer
    return res