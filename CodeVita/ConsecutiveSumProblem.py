# CodeVita
'''
Question 5 - Consecutive Sum Problem (Asked in TCS Codevita 2020, July)

Some prime numbers can be expressed as a sum of other consecutive prime numbers.

For Example:

. 5=2+3,
. 17=2+3+5+7,
. 41 = 2+3+5+7+11+13

Your task is to find out how many prime numbers which satisfy this property are present in the range 3 to N
subject to a constraint that summation should always start with number 2.

Write code to find out the number of prime numbers that satisfy the above-mentioned property in a given
range.

Input Format: First line contains a number N

Output Format: Print the total number of all such prime numbers which are less than or equal to N.

Example:

Input: 20 Output: 2
Input: 43 Output: 4
'''

import math
def isPrime(n):
    for i in range(2,int(math.sqrt(n))+1):
        if n % i == 0:
            return False
    return True
def countPrimeNumbers(n):
    count = 0
    prime_numbers = []
    for i in range(2,n):
        if isPrime(i):
            prime_numbers.append(i)
    
    cur_sum = 0
    for num in prime_numbers:
        cur_sum += num
        if cur_sum > n:
            break
        if isPrime(cur_sum):
            count += 1
    return (count - 1) # To exclude 2, as question demands from 3 to n

n = 43
print(countPrimeNumbers(n))