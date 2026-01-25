# LeetCode 504
# https://leetcode.com/problems/base-7/description/
def converToBase7(num):
    if num == 0: return '0'
    original_num = num
    if num < 0: num = abs(num)
    remainders = []
    while num > 0:
        rem = num % 7
        remainders.append(str(rem))
        num //= 7
    if original_num < 0: remainders.append('-')
    remainders.reverse()
    return ''.join(remainders)

    # Time : O(log 7)
    # Space : O(log 7)