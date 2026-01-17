# LeetCode 424
# https://leetcode.com/problems/longest-repeating-character-replacement/description/
def characterReplacement(s,k):
    # set longest = 0
    longest = 0
    # set l = 0
    l = 0
    # set counts array to store the count of each character
    counts = [0] * 26

    # perform sliding window
    for r in range(len(s)):
        # set count of each letter
        counts[ord(s[r]) - 65] += 1 # ord('A') - 65 = 0

        # while the window is invalid, decrement count and increment l
        while (r-l+1) > max(counts):
            counts[ord(s[r]) - 65] -= 1
            l += 1
        # now that the window is valid, set longest to max of longest and current window size
        longest = max(longest,(r-l+1))
    return longest