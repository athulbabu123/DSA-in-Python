# LeetCode 67
# https://leetcode.com/problems/add-binary/description/
def addBinary(a,b):
    a,b = int(a,2), int(b,2)

    while b != 0:
        without_carry = a ^ b
        carry = (a&b) << 1
        a, b = without_carry, carry
    return bin(a)[2:]

    # Time : O(A+B) -> A = no of bits in a, B = no of bits in B
    # Space : O(1)