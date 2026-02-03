# LeetCode 269
# https://leetcode.com/problems/alien-dictionary/description/
# Graph

def alienOrder(words):
    '''
    You are given a list of words sorted in an alien language. That is, it is sorted in order of an alien language. The sorting is such that, for the first character in two consecutive words that differs, the character in first word comes before the character in the second word. For example, if word1 = "wet", and word2 = "wef", then the first character that differs is 't' in word1 and 'f' in word2. So t comes before f. That is the idea behind sorting. Also, if both the words have same prefix, then the shorter word is smaller than the other. For example, if word1 = "werf", and word2 = "werft", the word1 is smaller than word2 since word1 has smaller length than word2. So, now that we understand the problem, now let's see how we can solve this problem. The idea is to build a graph based on the ordering of the characters in the alien dictionary and do a post order dfs to get the answer.
    '''
    # We first define a adjacency list for the ordering of the characters
    adj = {c:set() for word in words for c in word}

    # We iterate through each word in the list
    for i in range(len(words)-1):
        w1 = words[i] # This is the first word
        w2 = words[i+1] # This is the next word
        minLength = min(len(w1),len(w2)) # We need to find the minimum length of two words
        if len(w1) > len(w2) and w1[:minLength] == w2[:minLength]: # If the prefix of both words are same, then the word with shorter length comes first. But if the longer word comes first, then the ordering is invalid and we immediately return "" as answer.
            return ""
        for j in range(minLength): # If that is not the case, we iterate through 2 words until that character that differs.
            if w1[j] != w2[j]:
                adj[w1[j]].add(w2[j]) # If the characters are not matching, then we need to map that the character at first word comes before character at word2, so we add that in the adjacency list of the character of first word
                break # We only need to check till the first differing character
    
    visit = {} # We use this for returning from the dfs
    res = [] # This is going to store the result

    def dfs(c):
        if c in visit: # If we already visited, then we return the answer
            return visit[c]
        
        visit[c] = True # Else, we set it to True and iterate through its neighbors
        for nei in adj[c]:
            if dfs(nei):
                return True
        visit[c] = False
        res.append(c)
    for c in adj:
        if dfs(c): # We do the dfs for each character in adjacency list
            return ""
    res.reverse() # Since we are doing post order dfs, the answer will be in reverse order, so we reverse it to get the correct ordering
    return "".join(res) # Return the answer as a string by converting the list to string