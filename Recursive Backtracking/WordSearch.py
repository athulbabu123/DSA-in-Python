# LeetCode 79
# https://leetcode.com/problems/word-search/description/
def exist(board,word):
    # Get no of rows of board
    m = len(board)
    # Get no of columns of board
    n = len(board[0])
    # Get size of word
    word_length = len(word)

    # One test case that has a single letter as word and single letter as board, and it will not hit any of the below cases.
    # So we write a special test outside the recursive function that handles this special case
    if m == 1 and word_length == 1:
        # Return if the only letter in the board is the same as the letter in the word (technically return if they are same)
        return board[0][0] == word

    # Define the backtrack function
    def backtrack(pos,word_index): # pos is a tuple of (i,j) values and word_index is used for pointing to given word
        # Unpack pos to i and j
        i,j = pos

        # If word_index is equal to word_length, we get to the end of the word -> that means the word exist, so return True
        if word_index == word_length:
            return True
    
        # If the element at board[i][j] not equal to element at word[word_index], return False
        if board[i][j] != word[word_index]:
            return False
        
        # Else, we need to check for other letters in the word
        # But before that, set the current element to '#' to keep track that we already visited this and we cannot use this again
        # Store the element to char, so if we came to know that this path was not correct, then we can undo the change and backtrack again
        char = board[i][j]
        board[i][j] = '#'

        # Now we need to check the adjacent letters
        for i_off, j_off in [(0,1),(1,0),(-1,0),(0,-1)]: # (0,1) means current row, next column -> (move right), (1,0) means next row, current column -> (move down), (-1,0) mean previous row, current column -> (move up) and (0,-1) means current row, previous column -> (move left)
            # set row as i + i offset and column as j + j offset
            r,c = i + i_off, j + j_off
            # Now we need to check if the required letter exists in adjacent element
            # Before that we need to make sure that it is valid position
            # r is valid if it's value lies between 0 and m(not inclusive of m) and c is valid if it's value lies between 0 and n(not inclusive of n)
            if 0 <= r < m and 0 <= c < n:
                # If there exists a solution, return True
                if backtrack((r,c),word_index+1):
                    return True
        
        # Now that we tried all adjacent elements and didn't return True, then this path was incorrect
        # Undo the change done and return False
        board[i][j] = char
        return False
    
    # We need to iterate through each element and check if it returns True
    for i in range(m):
        for j in range(n):
            if backtrack((i,j),0):
                return True
        
    # If we didn't hit any case, simply return False
    return False

    # Time : O((m*n)^2)
    # Space : O(word_length)