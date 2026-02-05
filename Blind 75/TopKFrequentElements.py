# LeetCode 347
# https://leetcode.com/problems/top-k-frequent-elements/description/
# Hashmap and bucket sort
# Solution Link(video) https://leetcode.com/problems/top-k-frequent-elements/description/

def topKFrequent(nums,k):
    # We are given a list of numbers. We need to return the top k elements that occur most.
    # We use a count array to get the count of each num in the array
    count = {}
    # We use a freq array to store the elements that occur for some time, say i, at the ith index
    # We initialize it with empty list for each index
    freq = [[] for i in range(len(nums)) + 1] # len(nums)+1 since the array contains len(nums) items, so the maximum number of times a number can occur is len(nums) times, so we need a index to put that number
    # First we iterate through each num in nums to get the count of each num
    for num in nums:
        count[num] = 1 + count.get(num,0) # We add 1 to the existing count of that num, if we are seeing that num for the first time, then it will hit default case of count.get() and return 0, so we add 1 to 0 and set that count as the count of that num
    # After getting the count, we need to put the number at the correct index of freq array
    for n,c in count.items():
        # We need to put the number with count c at index c of the freq array. But there can be more than one number with the same count, so add it as a list. Hence, we append the number to the index position
        freq[c].append(n)
    # Now we need to iterate through the freq array and get the k most occuring numbers
    # res is going to contain the answer. We initialise it as an empty list.
    res = []
    for i in range(len(freq)-1,0,-1):
        # We are going through each item at the index(since it is a list of nums)
        for n in freq[i]:
            # We add it to res
            res.append(n)
            # If the res has k elements, then we got the answer, so we return res
            if len(res) == k:
                return res
            