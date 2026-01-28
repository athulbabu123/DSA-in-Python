# CodeVita
'''
Question 6 - kth largest factor of N Problem (Asked in TCS Codevita 2020, August)

A positive integer d is said to be a factor of another positive integer N if when N is divided by d, the remainder obtained is zero. For example, for number 12, there are 6 factors 1, 2, 3, 4, 6, 12. Every positive integer k has at least two factors, 1 and the number k itself. Given two positive integers N and k, write a program to print the kth largest factor of N.
Input Format: The input is a comma-separated list of positive integer pairs (N, k).
Output Format: The kth highest factor of N. If N does not have k factors, the output should be 1 .~

You can assume that N will have no prime factors which are larger than 13.

Example 1
Input: 12,3
Output: 4

Explanation: N is 12, k is 3. The factors of 12 are (1,2,3,4,6,12). The highest factor is 12 and
the third largest factor is 4. The output must be 4.
'''
def kthLargestFactor(n,k):
    factors = []
    for i in range(1,n+1):
        if n % i == 0:
            factors.append(i)
    return factors[-k]

n = 12
k = 3
print(kthLargestFactor(n,k))

# A better approach
def kthLargestFactor(n,k):
    count = 0
    for i in range(n,0,-1):
        if n % i == 0:
            count += 1
        if count == k:
            return i
n = 26
k = 2
print(kthLargestFactor(n,k))