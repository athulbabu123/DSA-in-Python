# LeetCode 771
# https://leetcode.com/problems/jewels-and-stones/

def numJewelsInStones(jewels,stones):
    jewels_in_hand = set(jewels)
    counter = 0
    for s in stones:
        if s in jewels_in_hand:
            counter += 1
    return counter

jewels = "aA"
stones = "aAAbbbb"
print(numJewelsInStones(jewels,stones))