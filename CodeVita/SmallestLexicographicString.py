# CodeVita 2023-24
def smallestLexicographicString(P,S):
    letters = set(S)
    lexicoGraphicString = ""
    for ch in P:
        if ch in letters:
            lexicoGraphicString += ch
    return lexicoGraphicString

P = "qwryupcsfoghjkldezvxbintma"
S = "ativedoc"
print(smallestLexicographicString(P,S))

# Alternate Approach - This approach deals with duplicate letters of S
def smallestLexicographicString(P,S):
    # We define a dictionary with index values of each character in P
    index_positions = {P[i] : i for i in range(26)}

    # We get a list of indices for each character in S
    indices = []
    for ch in S:
        indices.append(index_positions[ch])
    
    # Sort the indices list in ascending order
    indices.sort()

    ans = ""
    for index in indices:
        ans += P[index]
    
    return ans

P = "qwryupcsfoghjkldezvxbintma"
S = "ativedoca"
print(smallestLexicographicString(P,S))