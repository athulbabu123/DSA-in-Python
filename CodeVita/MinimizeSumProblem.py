# CodeVita
'''
Question 10 - Minimize the sum problem (Asked in TCS Codevita 2020, July)

Given an array of integers, perform atmost K operations so that the sum of elements of final array is minimum.

An operation is defined as follows -
- Consider any 1 element from the array, arr[i].
- Replace arr[i] by floor(arr[i]/2).
- Perform next operations on the updated array.
- The task is to minimize the sum after utmost K operations.

Constraints
1< N
K <= 10^5.


Input
- First line contains two integers N and K representing size of array and maximum numbers of operations that can be performed on the array respectively.
- Second line contains N space separated integers denoting the elements of the array, arr.

Output
- Print a single integer denoting the minimum sum of the final array.
'''
import heapq, math
def minimizeSum(nums,k):
    heap = []
    for num in nums:
        heapq.heappush(heap,(num*-1))
    for i in range(k):
        num = (heapq.heappop(heap) * -1)
        heapq.heappush(heap,(math.floor(num / 2))*-1)
    summ = 0
    for num in heap:
        summ += num * -1
    return summ

nums = [20,7,5,4]
k = 3
print(minimizeSum(nums,k))