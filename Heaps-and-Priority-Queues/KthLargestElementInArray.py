# LeetCode 215
# https://leetcode.com/problems/kth-largest-element-in-an-array/submissions/1890794620/
import heapq
def findKthLargest(nums,k):
    for i in range(len(nums)):
        nums[i] = -nums[i]

    heapq.heapify(nums)

    for _ in range(k-1):
        heapq.heappop(nums)
    return -heapq.heappop(nums)

# Alternate approach
def findKthLargest(nums,k):
    heap = []

    for num in nums:
        if len(heap) < k:
            heapq.heappush(heap,num)
        else:
            heapq.heappushpop(nums,num)
    return heap[0]